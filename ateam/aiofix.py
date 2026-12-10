"""Vá lỗi asyncio (Python ≤ 3.11): huỷ task đúng lúc `create_subprocess_exec` đang nối pipe thì treo vĩnh viễn.

Khi đóng vòng lặp (`asyncio.run`, aiohttp, Textual), mọi task bị huỷ cùng lúc, kể cả task `_connect_pipes` nội bộ của
transport. Lúc đó asyncio đóng transport (kill tiến trình) rồi `await transp._wait()`. Nhưng bản 3.11 chỉ trả kết quả
cho người chờ khi MỌI pipe đã nối và đã đóng; pipe chưa kịp nối (còn None) thì không bao giờ tới bước đó, nên tắt app
hoặc kết thúc test bị treo (vd checkpoint chạy `git` nền ngay sau khi gửi mục tiêu).

Bản vá: tiến trình đã thoát, transport đã bị đóng và còn pipe chưa nối thì trả mã thoát cho người chờ `_wait()`
luôn. Không đụng tới trường hợp bình thường (transport chưa đóng: pipe sẽ nối xong và đóng như cũ). Bản Python đã sửa
lỗi (người chờ được trả kết quả ngay khi tiến trình thoát) thì `_exit_waiters` đã trống, bản vá không làm gì."""

from __future__ import annotations


def install() -> None:
    try:
        from asyncio import base_subprocess
    except ImportError:  # pragma: no cover
        return
    cls = base_subprocess.BaseSubprocessTransport
    orig = cls._process_exited
    if getattr(orig, "_ateam_fix", False):
        return

    def _process_exited(self, returncode):
        orig(self, returncode)
        waiters = getattr(self, "_exit_waiters", None)
        pipes = getattr(self, "_pipes", None) or {}
        if (waiters and getattr(self, "_closed", False) and not getattr(self, "_finished", False)
                and any(p is None for p in pipes.values())):
            for w in waiters:
                if not w.done():
                    w.set_result(self._returncode)
            self._exit_waiters = []

    _process_exited._ateam_fix = True  # type: ignore[attr-defined]
    cls._process_exited = _process_exited
