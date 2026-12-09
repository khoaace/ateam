"""Tab Git và xem diff của giao diện web — bọc `gitops.GitRepo` và dữ liệu `diffview` thành JSON.

Diff gửi trình duyệt: mỗi dòng kèm token tô cú pháp (pygments) và đoạn chữ đổi trong dòng (`word_spans`);
`rows` ghép dòng cho kiểu hai cột (`split_rows`). Thao tác đổi nhánh/HEAD từ chối khi agent đang chạy (như TUI).
"""

from __future__ import annotations

import asyncio
import time
from dataclasses import asdict
from typing import TYPE_CHECKING

from aiohttp import web

from . import diffview, gitops
from .config import save_commit_agent
from .orchestrator import CHAT
from .i18n import tr

if TYPE_CHECKING:
    from .web import WebApp

MAX_DIFF_LINES = 4000   # mỗi file — như diffview.MAX_ROWS


# ---------------------------------------------------------------------------- diff → JSON
def _tok_class(ttype) -> str:
    """Lớp CSS ngắn cho một loại token pygments (tô màu ở app.css: .tk-k, .tk-s…)."""
    from pygments import token as T
    for kind, cls in ((T.Comment, "c"), (T.String, "s"), (T.Number, "n"), (T.Keyword, "k"),
                      (T.Name.Function, "f"), (T.Name.Class, "t"), (T.Name.Builtin, "b"),
                      (T.Name.Decorator, "d"), (T.Name.Tag, "k"), (T.Name.Attribute, "f"),
                      (T.Operator, "o"), (T.Generic.Heading, "k"), (T.Literal, "n")):
        if ttype in kind:
            return cls
    return ""


def highlight(lines: list[str], path: str) -> list[list[list[str]]]:
    """Token [[lớp, chữ], …] cho từng dòng — tô cả khối một lần để chuỗi/comment nhiều dòng vẫn đúng."""
    if not lines:
        return []
    code = "\n".join(lines)
    try:
        from pygments.lexers import get_lexer_for_filename
        from pygments.util import ClassNotFound
        try:
            lexer = get_lexer_for_filename(path, stripnl=False, ensurenl=False)
        except ClassNotFound:
            lexer = None
    except ImportError:  # pygments đi kèm rich/textual nên gần như luôn có
        lexer = None
    if lexer is None:
        return [[["", ln]] for ln in lines]
    out: list[list[list[str]]] = [[]]
    for ttype, value in lexer.get_tokens(code):
        cls = _tok_class(ttype)
        parts = value.split("\n")
        for i, part in enumerate(parts):
            if i:
                out.append([])
            if part:
                if out[-1] and out[-1][-1][0] == cls:
                    out[-1][-1][1] += part
                else:
                    out[-1].append([cls, part])
    out = out[:len(lines)]
    while len(out) < len(lines):
        out.append([])
    return out


def file_json(fd: diffview.FileDiff) -> dict:
    hunks, total = [], 0
    for h in fd.hunks:
        if total >= MAX_DIFF_LINES:
            break
        lines = h.lines[:MAX_DIFF_LINES - total]
        total += len(lines)
        h2 = diffview.Hunk(h.header, lines)
        texts = [ln.text.expandtabs(4) for ln in lines]
        old_idx = [i for i, ln in enumerate(lines) if ln.kind != "+"]
        new_idx = [i for i, ln in enumerate(lines) if ln.kind != "-"]
        toks: dict[int, list] = {}
        for i, t in zip(old_idx, highlight([texts[i] for i in old_idx], fd.path)):
            toks[i] = t
        for i, t in zip(new_idx, highlight([texts[i] for i in new_idx], fd.path)):
            if lines[i].kind == "+":
                toks[i] = t
        spans: dict[int, list] = {}
        for dels, adds in diffview._change_blocks(h2):
            for d, a in zip(dels, adds):
                spans[d], spans[a] = (list(map(list, s)) for s in diffview.word_spans(texts[d], texts[a]))
        hunks.append({
            "header": h.header,
            "lines": [{"k": ln.kind, "o": ln.old_no, "n": ln.new_no, "t": toks.get(i, [["", texts[i]]]),
                       "w": spans.get(i, [])} for i, ln in enumerate(lines)],
            "rows": [list(r) for r in diffview.split_rows(h2)],
        })
    return {"path": fd.path, "old_path": fd.old_path, "status": fd.status, "binary": fd.binary,
            "added": fd.added, "removed": fd.removed, "hunks": hunks,
            "truncated": sum(len(h.lines) for h in fd.hunks) > MAX_DIFF_LINES}


def diffset_json(ds: diffview.DiffSet, start: int = 0) -> dict:
    return {"tid": ds.tid, "title": ds.title, "base": ds.base, "head": ds.head, "start": start,
            "added": ds.added, "removed": ds.removed, "files": [file_json(f) for f in ds.files]}


# ---------------------------------------------------------------------------- trạng thái → JSON
def status_json(st: gitops.RepoStatus) -> dict:
    def row(f: gitops.FileChange, staged: bool) -> dict:
        icon, _ = gitops.file_icon(f, staged)
        return {"path": f.path, "orig": f.orig, "icon": icon}
    return {"is_repo": st.is_repo, "branch": st.branch, "oid": st.oid, "upstream": st.upstream,
            "ahead": st.ahead, "behind": st.behind, "stashes": st.stashes, "state": st.state, "error": st.error,
            "detached": st.detached, "clean": st.clean, "summary": gitops.summary_line(st),
            "groups": {"c": [row(f, False) for f in st.conflicts], "s": [row(f, True) for f in st.staged],
                       "w": [row(f, False) for f in st.unstaged + st.untracked]},
            # chế độ 📁 (cây thư mục): [độ sâu, đường dẫn, nhãn, là thư mục] — cùng gitops.tree_rows với TUI
            "trees": {k: [list(r) for r in gitops.tree_rows([f.path for f in fs])] for k, fs in
                      (("c", st.conflicts), ("s", st.staged), ("w", st.unstaged + st.untracked))}}


class GitWeb:
    """Route /api/git/* và thao tác `{"op": "git", "action": …}` của WebApp."""

    def __init__(self, app: "WebApp"):
        self.app = app
        self.repo = gitops.GitRepo(app.root)
        self.changes = 0  # số file thay đổi — số trên mục Git ở thanh bên (ảnh chụp trạng thái "git_changes")
        # nút nổi Git (gitpop.js): nhánh, lệch remote, xung đột — ảnh chụp trạng thái "git_info"
        self.info: dict = {"repo": False}
        self._changes_at = 0.0
        self._counting = False

    def poll_changes(self, every: float = 5) -> None:
        """Đếm lại số file thay đổi (chạy nền, tối đa mỗi `every` giây) — vòng gửi trạng thái gọi mỗi 0,5 giây."""
        if self._counting or time.time() - self._changes_at < every:
            return
        self._counting = True

        async def go() -> None:
            try:
                self._remember(await self.repo.status())
            except Exception:
                pass
            finally:
                self._changes_at, self._counting = time.time(), False
        asyncio.ensure_future(go())

    def _remember(self, st: gitops.RepoStatus) -> None:
        self.changes = len(st.files) if st.is_repo else 0
        self.info = {"repo": st.is_repo, "branch": st.branch, "detached": st.detached, "ahead": st.ahead,
                     "behind": st.behind, "state": st.state, "conflicts": len(st.conflicts),
                     "pr": self.pr_json(st.branch)} if st.is_repo else {"repo": False}

    def pr_json(self, branch: str) -> dict | None:
        """Link tạo/xem PR·MR sau lần push gần nhất (chip cạnh tên nhánh, nút trên toast) — None khi không có."""
        link = self.repo.pr_for(branch)
        return {"url": link["url"], "kind": link["kind"], "label": gitops.pr_label(link)} if link else None

    def routes(self) -> list:
        return [web.get("/api/git/status", self.api_status), web.get("/api/git/log", self.api_log),
                web.get("/api/git/branches", self.api_branches), web.get("/api/git/stashes", self.api_stashes),
                web.get("/api/git/diff", self.api_diff), web.get("/api/diff/{tid}", self.api_task_diff),
                web.get("/api/git/conflict", self.api_conflict)]

    async def api_status(self, r: web.Request) -> web.Response:
        st = await self.repo.status()
        self._remember(st)
        self._changes_at = time.time()
        out = status_json(st)
        if r.query.get("numstat") and st.is_repo:  # nút nổi Git: +/− dòng cạnh từng file
            out["numstat"] = await self.repo.numstat()
        out["has_commits"] = bool(st.oid)
        out["pr"] = self.pr_json(st.branch)
        out["busy"] = len(self.app.orch.runs)
        return web.json_response(out)

    async def api_log(self, r: web.Request) -> web.Response:
        # không cần `git status` trước (trình duyệt gọi cùng lúc với /api/git/status mỗi 3 giây):
        # chưa phải repo / chưa có commit thì `git log` lỗi và repo.log trả []
        return web.json_response([asdict(c) for c in await self.repo.log(int(r.query.get("n", 80)))])

    async def api_branches(self, _r: web.Request) -> web.Response:
        return web.json_response([asdict(b) for b in await self.repo.branches()])

    async def api_stashes(self, _r: web.Request) -> web.Response:
        return web.json_response([asdict(s) for s in await self.repo.stashes()])

    async def api_diff(self, r: web.Request) -> web.Response:
        """?kind=staged|unstaged|conflict|file&path=… hoặc ?commit=<sha>."""
        q = r.query
        if q.get("commit"):
            commits = [c for c in await self.repo.log(200) if c.sha.startswith(q["commit"])]
            if not commits:
                return web.json_response({"error": tr("Không thấy commit {v}", v=q["commit"])})
            ds = await self.repo.commit_diffset(commits[0])
            if not ds.files:
                return web.json_response({"error": tr("Commit {short} không đổi file nào (vd commit merge)",
                                                      short=commits[0].short)})
            return web.json_response(await asyncio.to_thread(diffset_json, ds))
        path, kind = q.get("path", ""), q.get("kind", "unstaged")
        if kind == "conflict":
            ds = diffview.DiffSet(0, tr("Xung đột · {path}", path=path),
                                  diffview.parse_unified(await self.repo.diff_text("HEAD", "--", path)), "HEAD", None)
        elif kind == "file":  # palette tab Code: thay đổi của đúng file này (chưa stage, không có thì đã stage)
            for staged in (False, True):
                ds = await self.repo.changes_diffset(staged=staged)
                if any(f.path == path for f in ds.files):
                    break
            else:
                return web.json_response({"error": tr("{v}: không có thay đổi so với git", v=path)})
        else:
            ds = await self.repo.changes_diffset(staged=kind == "staged")
        if not ds.files:
            return web.json_response({"error": tr("Không có diff để xem")})
        start = next((i for i, f in enumerate(ds.files) if f.path == path), 0)
        return web.json_response(await asyncio.to_thread(diffset_json, ds, start))

    async def api_conflict(self, r: web.Request) -> web.Response:
        """Các khối xung đột của một file (popup giải quyết xung đột)."""
        return web.json_response(await self.repo.conflict_info(r.query.get("path", "")))

    async def api_task_diff(self, r: web.Request) -> web.Response:
        res = await self.app.orch.diff_files(int(r.match_info["tid"]))
        if isinstance(res, str):
            return web.json_response({"error": res})
        if not res.files:
            return web.json_response({"error": tr("Task #{tid} không thay đổi file nào.", tid=res.tid)})
        return web.json_response(await asyncio.to_thread(diffset_json, res))

    # ------------------------------------------------------------------ thao tác
    BUSY = {"pull", "checkout", "create_branch", "merge", "stash_push", "stash_apply", "stash_pop", "revert",
            "undo", "continue", "discard_all"}  # discard_all: reset --hard + clean xoá luôn phần agent đang sửa

    async def op(self, d: dict) -> tuple:
        """Một thao tác git. Trả (lời nhắn, mức[, thêm]) — mức ok/warn như TUI (git_do)."""
        g, act = self.repo, d.get("action")
        paths = [p for p in (d.get("paths") or ([d["path"]] if d.get("path") else [])) if p]
        runs = self.app.orch.runs
        if act in self.BUSY and runs:
            return tr("Đang có {v} task chạy — đợi xong (hoặc Ctrl+K huỷ) rồi hẵng đổi nhánh/pull/stash",
                      v=len(runs)), "warn"
        if act == "commit_agent":  # chọn agent viết commit message (dùng chung TUI, lưu state.json)
            name = str(d.get("name") or "")
            if name and name not in self.app.cfg.active_agents():
                return tr("Không có agent '{name}'", name=name), "warn"
            self.app.cfg.commit_agent = name
            save_commit_agent(name)
            return "", ""
        if act == "ai_message":
            ok, msg = await self.app.orch.commit_message()
            return (tr("✨ Đã điền commit message — sửa nếu cần rồi commit"), "ok", {"git_msg": msg}) if ok \
                else (msg, "warn")
        if act == "agent":  # 🤖 popover: nhờ agent làm việc git
            who = str(d.get("name") or "") or self.app.orch.commit_agent()
            tasks = [self.app.db.task(tid) for tid in runs]
            busy = [t for t in tasks if t and t.source != CHAT]  # lượt chat khác không đụng repo theo kế hoạch
            if busy and d.get("new", True):
                return tr("Đang có {v} task chạy — đợi xong (hoặc Ctrl+K huỷ) rồi hẵng nhờ agent sửa git",
                          v=len(busy)), "warn"
            ok, msg = await self.app.orch.git_agent(who, str(d.get("prompt") or ""), new=bool(d.get("new", True)))
            if ok:  # hộp log của agent (popover, popup chat) thấy yêu cầu vừa gửi
                self.app._queue({"k": "log", "task": None, "agent": who,
                                 "line": tr("› bạn: {text}", text=str(d.get("prompt") or "").strip())})
            return msg, "ok" if ok else "warn", {"agent": who, "started": ok}
        if act == "ai_resolve":
            ok, msg = await self.app.orch.resolve_conflicts(paths or None)
            return msg, "ok" if ok else "warn"
        if act == "last_message":
            return "", "", {"git_msg": await g.last_message()}
        if act == "commit":
            st = await g.status()
            msg = str(d.get("message") or "").strip()
            amend = bool(d.get("amend"))
            if not msg and not amend:
                return tr("Gõ commit message trước (hoặc bấm ✨ để trưởng nhóm viết)"), "warn"
            ok, out = await g.commit(msg, amend=amend, all_changes=not st.staged, no_verify=bool(d.get("no_verify")))
            return out, "ok" if ok else "warn", {"committed": ok}
        calls = {
            "stage": lambda: g.stage(paths), "unstage": lambda: g.unstage(paths),
            "stage_all": g.stage_all, "unstage_all": lambda: g.unstage(), "discard": lambda: g.discard(paths),
            "discard_all": g.discard_all,
            "fetch": g.fetch, "pull": g.pull, "push": lambda: g.push(force=bool(d.get("force"))),
            "abort": g.abort, "init": g.init,
            "checkout": lambda: self._checkout(d.get("name", ""), stash=bool(d.get("stash"))),
            "create_branch": lambda: g.create_branch(d.get("name", ""), start=str(d.get("start") or "")),
            "rename_branch": lambda: g.rename_branch(d.get("name", ""), d.get("new", "")),
            "delete_branch": lambda: g.delete_branch(d.get("name", ""), force=bool(d.get("force"))),
            "merge": lambda: g.merge(d.get("name", "")),
            "stash_push": lambda: g.stash_push(str(d.get("message") or "")),
            "stash_apply": lambda: g.stash_apply(d.get("stash") or "stash@{0}", pop=False),
            "stash_pop": lambda: g.stash_apply(d.get("stash") or "stash@{0}", pop=True),
            "stash_drop": lambda: g.stash_drop(d.get("stash") or "stash@{0}"),
            "revert": lambda: g.revert(d.get("sha", "")), "undo": g.reset_soft,
            "resolve_block": lambda: g.resolve_block(d.get("path", ""), int(d.get("index", -1)),
                                                     str(d.get("choice") or "")),
            "take_ours": lambda: g.take_side(paths, "ours"), "take_theirs": lambda: g.take_side(paths, "theirs"),
            "mark_resolved": lambda: g.mark_resolved(paths), "continue": g.continue_op,
        }
        if act not in calls:
            return tr("Không hiểu thao tác {op}", op=f"git {act}"), "warn"
        ok, msg = await calls[act]()
        if act == "push" and ok and self.repo.last_pr:  # toast "Đã push" kèm nút 🔗 Tạo Pull/Merge Request
            return msg, "ok", {"pr": self.pr_json(self.repo.last_pr["branch"])}
        if act == "checkout" and not ok and not d.get("stash") and ("overwritten" in msg or "stash" in msg):
            return msg, "warn", {"need_stash": True}  # thay đổi chưa commit đụng nhánh đích: hỏi stash rồi chuyển
        return msg, "ok" if ok else "warn"

    async def _checkout(self, name: str, stash: bool = False) -> tuple[bool, str]:
        """Chuyển nhánh; `stash`: cất thay đổi chưa commit trước (kể cả file mới), chuyển lỗi thì lấy lại ngay."""
        g = self.repo
        if not stash or (await g.status()).clean:
            return await g.checkout(name)
        ok, msg = await g.stash_push(tr("ateam: tự stash trước khi chuyển sang {name}", name=name))
        if not ok:
            return ok, msg
        ok, msg = await g.checkout(name)
        if not ok:
            await g.stash_apply("stash@{0}", pop=True)
            return ok, msg
        return True, tr("{msg} — thay đổi cũ đã cất vào stash", msg=msg)

    async def command(self, cmd: str, rest: str) -> tuple | None:
        """/git, /commit, /push, /pull, /fetch, /branch, /checkout, /stash — cùng nghĩa TeamApp.git_command."""
        if cmd == "git":
            if not rest:
                return "", "", {"open": {"view": "git"}}
            return self.app.run_shell("git " + rest)  # lệnh git bất kỳ: chạy ở tab Terminal
        if cmd == "commit":
            if not rest:
                return "", "", {"open": {"view": "git", "git_ai": True}}
            words = rest.split()
            skip = words[0] in ("--no-verify", "-n")
            msg = " ".join(words[1:]) if skip else rest
            if not msg:
                return tr("Dùng: /commit [--no-verify] <message>"), "warn"
            return await self.op({"action": "commit", "message": msg, "no_verify": skip})
        if cmd == "push":
            return await self.op({"action": "push", "force": rest in ("-f", "--force", "force")})
        if cmd in ("pull", "fetch"):
            return await self.op({"action": cmd})
        if cmd == "pr":  # toast kèm nút 🔗 (mở tab mới phải do người dùng bấm, trình duyệt chặn popup tự mở)
            pr = self.pr_json((await self.repo.status()).branch)
            if not pr:
                return tr("Chưa có link Pull Request — push nhánh (không phải main) lên GitHub/GitLab trước"), "warn"
            return pr["url"], "ok", {"pr": pr}
        if cmd == "branch":
            if not rest:
                return "", "", {"open": {"view": "git", "modal": "branches"}}
            return await self.op({"action": "create_branch", "name": rest})
        if cmd == "checkout":
            return await self.op({"action": "checkout", "name": rest})
        if cmd == "stash":
            if rest in ("pop", "apply"):
                return await self.op({"action": "stash_" + rest})
            if rest in ("list", "ls"):
                return "", "", {"open": {"view": "git", "modal": "stash"}}
            return await self.op({"action": "stash_push", "message": rest})
        return None
