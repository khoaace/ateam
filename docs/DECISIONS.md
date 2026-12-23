# Các quyết định thiết kế

Mỗi mục: quyết định, lý do, và điều sẽ khiến nên xem lại. Đọc trước khi "dọn" code — nhiều chỗ trông
thừa là có chủ đích.

## 1. Gọi CLI headless, không gọi API mô hình

**Quyết định**: mỗi agent là một CLI có sẵn (`claude -p`, `codex exec`, `agy -p`, `opencode run`) chạy
như tiến trình con. **Lý do**: dùng gói đăng ký và cấu hình sẵn có của người dùng, không cần API key,
mỗi CLI tự lo đọc/sửa file và công cụ của nó; thêm agent mới chỉ là thêm vài dòng cấu hình.
**Đánh đổi**: không có số token chính xác, phụ thuộc định dạng output và cờ của từng CLI.

## 2. Giao thức bằng văn bản trong output, không bằng MCP

**Quyết định**: agent báo kết quả bằng dòng `SUMMARY:`, giao việc bằng khối `<<<DELEGATE …>>>`,
ghi chú bằng `<<<NOTE>>>`; trưởng nhóm trả JSON. **Lý do**: hoạt động với mọi CLI kể cả khi agent bị
sandbox chặn ghi ra ngoài thư mục làm việc (Codex `--sandbox workspace-write` không ghi được `.ateam/team.db` từ
worktree) hoặc không được chạy lệnh shell. Lệnh `ateam add/note` vẫn có cho agent chạy được shell.
**Xem lại nếu**: muốn agent giao việc *giữa chừng* và chờ kết quả — khi đó cần MCP server của ateam.

## 3. SQLite làm bảng việc

**Lý do**: nhiều tiến trình (TUI, `ateam add` do agent gọi, CLI khác) cùng ghi; WAL + `busy_timeout`
đủ cho vài chục task; không cần server. TUI đọc lại DB định kỳ thay vì nghe sự kiện nên thấy cả thay
đổi từ ngoài.

## 4. Một vòng lặp asyncio, không thread

**Lý do**: Textual đã chạy asyncio; tiến trình con và pty đọc qua `asyncio`/`add_reader`. Tránh khoá
và race giữa thread với DB/TUI. **Hệ quả**: không bao giờ gọi API chặn (`subprocess.run`,
`time.sleep`) trong orchestrator/TUI.

## 5. Chạy `agy` qua pty

**Lý do**: `agy -p` không in gì (thoát 0) hoặc treo khi stdout không phải terminal. Pty 220 cột cho
output đầy đủ; `clean_line` bỏ mã ANSI và `\r`. Task thoát 0 nhưng không in gì bị coi là lỗi để lộ
ra tình huống này.

Từ agy 1.4.4 ateam thêm `--output-format stream-json` (`stream_args`): ở chế độ chữ agy chỉ in câu trả lời cuối nên
ô agent trống vài phút như treo, không có id phiên (mỗi lần sửa / retry mở phiên mới, đọc lại code, trả lại ~10K token
system prompt chưa cache) và không có token thật. Đo 21/10/2026: mỗi lượt agy tốn ~8–9 giây khởi động trước khi gọi
model; `--conversation` dùng lại phiên đọc ~9K token từ cache. stream-json chạy được cả không có pty, nhưng vẫn giữ
`pty = true` vì `agy models` / `agy -p /usage` (không qua `argv()`) cần terminal.

## 6. Chèn cờ model/effort ngay trước prompt

**Lý do**: một số CLI viết bằng Go `flag` dừng đọc cờ ở đối số vị trí đầu tiên, và `-p` của vài CLI
nhận prompt làm giá trị; đặt cờ trước `-p`/prompt an toàn cho cả hai kiểu. Cờ nằm trong cấu hình
(`model_args`/`effort_args`) vì mỗi CLI gọi khác nhau (Codex dùng `-c model_reasoning_effort=…`,
OpenCode dùng `--variant`).

## 7. Kế hoạch ở trạng thái nháp mặc định

**Lý do**: nhìn kế hoạch vài giây rẻ hơn nhiều so với 4 agent chạy sai hướng hàng chục phút. Tắt bằng
`approve_plan = false`. Task bổ sung sau review cũng đi qua bước này.

## 8. Worktree theo task, merge `--no-ff`, xung đột thì dừng

**Lý do**: cho phép nhiều agent sửa code song song mà không ghi đè nhau; mỗi task là một commit merge
rõ ràng, dễ revert. ateam không tự giải xung đột (agent có thể giải sai một cách âm thầm) — task chuyển
`conflict`, nhánh được giữ. Task phụ thuộc chạy trên HEAD *sau khi* task trước đã merge.
**Hạn chế**: worktree yêu cầu chạy ở gốc repo đã có commit; ở chế độ shared không tách được diff theo task.

## 9. Verify chạy trong thư mục của task và giao sửa kèm log

**Lý do**: agent hay báo "xong" khi test còn đỏ. Chạy lệnh của người dùng là phán quyết khách quan; giao
lại kèm 120 dòng cuối output cho đúng agent (đã có ngữ cảnh) hoặc agent sửa lỗi chỉ định. `only_when_changed`
tránh chạy test cho task chỉ đọc/nghiên cứu. Ở chế độ shared, test thấy cả thay đổi của task khác
đang chạy song song — chấp nhận được; dùng worktree nếu cần tách bạch.

## 10. Nhận diện hết hạn mức bằng mẫu chữ, chỉ khi agent thất bại hoặc in ít

**Lý do**: không CLI nào có mã thoát riêng cho rate limit. Thoát lỗi thì dò mẫu rộng ở 30 dòng cuối; thoát mã 0 chỉ
khi in ≤ 3 dòng, không phải câu trả lời theo giao thức (SUMMARY / JSON / `<<<…>>>`) và khớp mẫu chặt ("usage limit
reached", "you've hit your limit"…) — `claude -p` chỉ in câu trả lời cuối nên câu trả lời ngắn nhắc "rate limit", "quota",
429, 503 từng bị coi là hết hạn mức: agent nghỉ 30 phút, task bị agent khác làm lại từ đầu (sửa 21/10/2026). Lỗi lặp lại
khớp mẫu (quota hết hẳn, cấu hình sai) xếp lại tối đa `MAX_REQUEUES` lần rồi thành lỗi. Cooldown lưu toàn cục vì hạn mức
theo tài khoản, không theo dự án. **Xem lại nếu**: thêm CLI có output JSON nêu rõ lỗi hạn mức — nên đọc trường đó thay vì regex.

## 11. UI tiếng Việt, prompt tiếng Anh

**Lý do**: người dùng là developer Việt Nam; mô hình tuân thủ định dạng (JSON, SUMMARY) ổn định hơn
với hướng dẫn tiếng Anh. Prompt dặn agent viết tiêu đề/nội dung theo ngôn ngữ của mục tiêu.

## 12. Trang docs trên Cloudflare Workers (static assets), build bằng Python

**Lý do**: tài khoản người dùng đã dùng nhiều Workers; Workers Builds nối với GitHub nên mỗi push lên
`main` tự deploy; `wrangler.jsonc` có `build.command` nên `npx wrangler deploy` tự dựng `dist/`.
Python có sẵn trong image build (không cần npm package để nén zip). Cài một lệnh (`scripts/get.sh`)
tải từ GitHub nên không phụ thuộc domain của trang docs.

## 13. Giao diện web riêng (aiohttp + JS thuần), một server một bộ lập lịch

**Lý do**: người dùng muốn giao diện web hiện đại (Kanban, nút bấm) và đủ chức năng như terminal. Server aiohttp
giữ *một* `Orchestrator` cho mọi tab → mở nhiều tab không chạy trùng task (bảng việc chưa có bước "nhận task" nguyên
tử). Trang là HTML/CSS/JS thuần trong gói: không cần npm/build lúc chạy (CI và gói zip chỉ có Python), chạy offline.
aiohttp là extra không bắt buộc (`ateam[web]`). Đẩy *ảnh chụp* trạng thái thay vì diff sự kiện: đơn giản, đúng cả khi
CLI/agent khác ghi DB. Logic nằm trong màn hình Textual (wizard /setup, form /custom, báo cáo /usage…) được tách ra
`wizard.py`/`reports.py` để hai giao diện dùng chung; riêng bộ điều phối lệnh `/…` viết hai nơi (lệnh TUI gắn chặt
widget) — test đối chiếu `tui.COMMANDS` giữ chúng đồng bộ. Chỉ nghe `127.0.0.1` + kiểm Host/Origin vì giao diện chạy
được shell.
**Từ xa (`--tunnel`/`--host`/`--public-url`)**: token ngẫu nhiên 256 bit lưu `.ateam/web_token` thay vì mật khẩu —
không có gì để đoán, quét QR là vào. Token vào bằng `/?t=` một lần rồi đổi thành cookie HttpOnly + SameSite=Strict
(fetch/WebSocket tự gửi, không phải sửa ~30 chỗ gọi API, token không nằm lại trong lịch sử/Referer). Ở chế độ từ xa
*mọi* request cần token kể cả từ 127.0.0.1 (cloudflared nối vào từ localhost nên không phân biệt được) và bỏ danh sách
Host (tunnel/domain/IP LAN đều hợp lệ): DNS rebinding không mang được cookie của host thật; còn Origin phải trùng Host.
Chế độ cục bộ giữ như cũ (không token) để không làm phiền người chỉ dùng trên máy. QR tự viết (`qr.py`, ~250 dòng)
thay vì thêm dependency. Quick tunnel (`trycloudflare.com`) vì không cần tài khoản; named tunnel người dùng tự chạy.
**Giữ phiên (`--resume`) và `<<<ASK>>>`**: id phiên do ateam tự đặt khi CLI cho phép (`--session-id`, chắc chắn hơn
đoán file) hoặc bắt từ header (`codex: session id:`); preset theo tên binary trong code (`SESSION_PRESETS`) để không
phải tăng `CONFIG_VERSION`. Chỉ resume khi có *lý do* (cột `tasks.resume` = prompt ngắn) và cùng agent; mất phiên →
chạy lại với prompt đầy đủ, nên resume không bao giờ làm task hỏng hơn trước. Câu hỏi của agent dùng chung khung
/grill (đã quen tay) và trạng thái `asking` thuộc `ACTIVE` để mục tiêu không kết thúc khi còn câu hỏi.
**Editor**: CodeMirror 6 + `@replit/codemirror-vim` đóng gói một lần (`scripts/editor/`, esbuild) thành
`webui/vendor/codemirror.js` (~1,2 MB, ~400 KB nén) và commit vào repo — không CDN, không Node lúc chạy; chỉ gói
~25 ngôn ngữ phổ biến (gói `language-data` đầy đủ 1,7 MB). Vim thật (`:w`, chế độ, thanh ghi) thay vì port `VimState`
của TUI sang JS.
`ateam web --tui` giữ cách cũ (textual-serve chạy chính `ateam tui`, mỗi tab một tiến trình → khoá
`.ateam/tui.lock`, phiên thứ hai thấy `BusyApp`; `/lang` không `execv` vì tiến trình mới sẽ mồ côi, giữ khoá).
**Xem lại nếu**: cần truy cập từ máy khác (cần token + TLS); cần nhiều tiến trình cùng lập lịch (nhận task nguyên
tử trong SQLite); cần đổi theme Textual trên web (hiện web chỉ dùng chung màu nhấn).

## 14. Chat với agent = các lượt headless nối phiên; terminal thật chỉ là lối "tiếp quản"

**Lý do**: người dùng muốn nói chuyện với một agent như trong CLI của nó. Nhúng CLI tương tác làm kênh chính thì ateam
mất hết thứ nó dựa vào (SUMMARY, `<<<ASK>>>`, thống kê, phân loại lỗi/hết hạn mức) vì giao diện toàn màn hình không
bóc được. Nên chat chính là chuỗi task `source="chat"` chạy headless và `--resume` đúng phiên (hạ tầng của `/continue`),
còn nút ⌨ / `/term` mở CLI thật trên *cùng phiên* cho lúc cần slash command, hỏi quyền từng bước… — phần đó ateam
không theo dõi. Câu trả lời của claude `-p` chỉ hiện khi xong lượt (chưa stream, xem ROADMAP).
**Xem lại nếu**: đọc được output JSON stream của từng CLI (khi đó chat có thể hiện chữ dần và đếm token thật).

## 15. Rule của dự án gửi kèm prompt, không ghi vào AGENTS.md / CLAUDE.md

**Lý do**: mỗi CLI tự đọc một kiểu file (claude `CLAUDE.md` + `AGENTS.md`, agy `GEMINI.md` + `.agents/rules`, grok
`.grok/rules`…), agent tuỳ chỉnh có thể không đọc file nào, và ghi vào file trong repo của người dùng thì đụng file họ
tự viết / lẫn vào commit. Gửi kèm prompt (ở `argv_for`) thì agent nào cũng nhận, chọn được người nhận theo agent/vai
trò, lưu ngoài repo. Đổi lại tốn thêm token mỗi lượt mới (lượt `--resume` không gửi lại) và rule chỉ có tác dụng khi
chạy qua ateam. Người dùng chọn cách này (18/10/2026).
**Xem lại nếu**: người dùng muốn rule có tác dụng cả khi mở CLI ngoài ateam (khi đó ghi một khối do ateam quản lý vào
`AGENTS.md`), hoặc muốn chia sẻ rule qua git.

## 16. Prompt gọn: ít task, phạm vi hẹp, review tiếp phiên lập kế hoạch

**Lý do**: agent tốn thời gian ở những việc không ai yêu cầu: trưởng nhóm đọc gần hết repo rồi chia nhiều task
(kể cả task "viết test"/"review" mà ateam đã tự làm qua `/verify` và review), thành viên refactor lan, chạy cả bộ test
nhiều lần, viết câu trả lời và `SUMMARY` dài (bị gửi tiếp cho task sau và lượt review). Prompt giờ dặn: khám phá vừa đủ,
ít task nhất (1 nếu một agent làm được), prompt task ngắn (làm gì / ở đâu / xong khi nào); thành viên làm thay đổi nhỏ
nhất, chỉ đọc file cần, biết các task song song (`siblings`) để không làm chồng, biết lệnh `/verify` ateam sẽ tự chạy
nên chỉ chạy test liên quan, `SUMMARY` ≤ ~5 dòng. Review tiếp tục phiên lập kế hoạch (`keep_session`) — trưởng nhóm
đã đọc code lúc đó, CLI dùng được prompt cache — và tin vào kết quả task + dòng "verification … passed" trong
`_results_text`; chỉ giao thêm việc cho lỗi thật / yêu cầu thiếu, vòng cuối không viết task (đằng nào cũng bị bỏ).
Người dùng chọn: vẫn review mọi mục tiêu, chia ít task, chỉ chạy test liên quan (20/10/2026). Cập nhật 21/10/2026:
lệnh cấm task test / review được thay bằng luật theo preset chất lượng (#19); "review mọi mục tiêu" giữ cho preset
Tự quyết / Chặt chẽ, preset Nhanh bỏ review cuối khi mọi task xong và qua kiểm tra.
**Xem lại nếu**: kế hoạch hay thiếu việc (prompt quá ngắn), hoặc review bỏ sót lỗi vì không tự kiểm.

## 17. Bóc output: bỏ phần CLI in lại prompt, vá JSON thiếu dấu đóng cuối

**Lý do**: `codex exec` in lại cả prompt (`user\n<prompt>`) trước câu trả lời, cả khi làm trưởng nhóm lẫn thành viên.
Các mẫu trong prompt (JSON câu hỏi `{"question": "..."}`, khối `<<<DELEGATE to="MEMBER_NAME">>>`, luật `SUMMARY:`) bị
bóc nhầm thành câu hỏi "...", việc giao cho `MEMBER_NAME`… Model còn có lúc quên `]` cuối mảng kế hoạch (gpt-6.1-sol,
20/10/2026) → "không trả về kế hoạch JSON hợp lệ". Giờ `strip_echo` cắt output tới hết 3 dòng cuối của prompt (khớp
liên tiếp — không so nguyên văn cả prompt vì CLI nhận bản đã kèm rule và đổi `@file`) trước khi bóc kế hoạch / review /
hỏi đáp / ASK / NOTE / SUMMARY; `extract_json` vá dấu `]`/`}` còn thiếu khi JSON hỏng đúng ở cuối dòng (không vá chỗ
hỏng giữa dòng như `[<ids>]` của mẫu); `question_from` bỏ câu hỏi không có chữ; `parse_delegations` bỏ `MEMBER_NAME`
(đọc lại từ file log khi merge). Agent giả lập `codex` in lại prompt như bản thật để test bắt được lỗi loại này.
**Xem lại nếu**: thêm CLI in lại prompt theo kiểu khác (cắt ngắn, đổi định dạng) — khi đó chỉ còn lớp lọc mẫu bảo vệ.

## 18. Bản tổng quan dự án (`/init`) ở `.ateam/project.md`, tiếng Anh, gửi kèm prompt, cập nhật bằng tay

**Lý do**: mỗi kế hoạch và mỗi task, trưởng nhóm / thành viên lại đọc repo để biết code ở đâu, lệnh test là gì — tốn
token lặp lại. `/init` cho trưởng nhóm tìm hiểu một lần, ghi bản đồ gọn; ateam gửi kèm prompt của **trưởng nhóm** (lập
kế hoạch, `/grill`, kế hoạch tiếp, task giao cho trưởng nhóm). Thành viên không nhận cả bản: trưởng nhóm ghi phần task
cần (file, lệnh test, quy ước) vào prompt task — trước đây mọi task đều kèm cả bản (tới 12.000 ký tự, ~3K token mỗi task,
CLI phiên mới không có cache), người dùng chọn đổi (21/10/2026). Task không do trưởng nhóm viết (`/task`, workflow không
có bước của trưởng nhóm) thì agent tự đọc code như khi chưa `/init`. Lưu trong `.ateam/` (đã gitignore) thay vì ghi `AGENTS.md`:
không đụng file người dùng tự viết, không lẫn vào commit, mở sửa được ở tab Code. Viết tiếng Anh: chỉ agent đọc, tốn ít
token hơn tiếng Việt. Không tự cập nhật sau mỗi mục tiêu (tốn thêm một lượt trưởng nhóm): meta giữ commit lúc viết, prompt
kèm danh sách file đã đổi từ đó, `/init` lại chỉ cập nhật theo các thay đổi; quá `STALE_COMMITS` commit thì nhắc.
Lượt trưởng nhóm tiếp phiên đã nhận bản tổng quan (các câu `/grill` sau, lập kế hoạch sau `/grill`, `/continue`) chỉ nhận
một dòng nhắc; review không gửi. Người dùng chọn cách này (21/10/2026). Review cùng ngày bổ sung: `AGENTS.md` mọi CLI có
sẵn tự nạp nên prompt `/init` dặn không chép lại nó (chép lại = gửi hai lần mỗi task); `/init` không có gì đổi thì không
gọi agent; `/init` dùng timeout của agent và hết giờ không chuyển agent dự phòng (agent khác cũng phải khám phá lại
từ đầu, tốn gấp đôi).
**Xem lại nếu**: người dùng muốn bản tổng quan có tác dụng khi mở CLI ngoài ateam / chia sẻ qua git (xuất ra
`AGENTS.md`), hoặc thấy nó cũ quá nhanh (khi đó cho trưởng nhóm cập nhật sau review).

## 19. Trưởng nhóm quyết test / review code theo preset của dự án; kiểm tra cuối do ateam quyết bằng luật

**Quyết định**: item kế hoạch có `"type"` (`code` mặc định | `review` | `verify` — cột `tasks.kind`; bước workflow
cũng có). Trưởng nhóm chỉ quyết hai việc cần phán đoán: viết test ở đâu (ngay trong task code, hay task riêng cho
agent khác khi logic lớn/rủi ro) và có cần task `review` (agent khác tác giả) không — theo preset `quality` của dự
án (`fast` / `auto` / `strict`, chọn ở popup *Luồng mặc định*). Kiểm tra cuối (`verify`: ateam chạy lệnh `/verify`
một lần trên kết quả gộp, fail mới gọi agent sửa) do `_apply_checks` thêm khi có lệnh verify và ≥2 task chạy song
song — không hỏi trưởng nhóm.
**Lý do**: đo trên `.ateam/team.db` của repo này, mỗi lượt `claude -p` mới tốn cố định ~15–20K token cache_write +
~10K cache_read dù prompt chỉ ~500 token, nên chi phí đi theo *số lượt gọi*: test viết ngay trong task code (cùng
phiên) rẻ hơn task riêng, review chỉ đáng khi rủi ro. Kiểm tra cuối chỉ phụ thuộc đồ thị phụ thuộc mà ateam biết
chắc — hỏi LLM vừa tốn token vừa có thể sai; chuỗi tuần tự không cần vì task cuối đã được kiểm tra trên kết quả
gộp. Worktree kiểm tra từng nhánh nhưng trước đây không ai kiểm tra sau khi merge (review cuối lại được báo
"passed"); shared thì task song song thấy thay đổi dở của nhau (fail giả, sửa nhầm file của task kia). Task được
kiểm tra cuối bao bỏ kiểm tra riêng ở cả hai chế độ, và task kiểm tra cuối chạy lệnh ngay không chờ suất song song /
suất agent / hạn mức (chỉ khi fail mới chờ agent sửa rảnh) — tổng thời gian như bản cũ: N lần chạy test trong suất của
từng task thành một lần sau khi gộp. Người dùng chọn tốc độ như bản cũ (21/10/2026); đổi lại ở worktree, lỗi do
trưởng nhóm sửa trong phiên mới thay vì tác giả sửa trong phiên còn ấm. Chọn loại task
thay vì đổi kế hoạch thành object: tương thích ngược, dùng lại bộ lập lịch, bảng việc, `/retry`, `/assign`. Task
review tự sửa lỗi nhỏ, giao lỗi lớn cho tác giả qua `<<<DELEGATE>>>` (kiểm tra cuối được nối để chờ cả việc giao
thêm) — ít lượt hơn để review cuối mở vòng mới. Task có task khác chờ (thiết kế, phân tích, review) bàn giao bằng
SUMMARY tới ~40 dòng (`HANDOFF_MAX`) thay vì ≤5 dòng. Người dùng chọn (21/10/2026): chỉ preset Nhanh được bỏ review
cuối, reviewer tự sửa lỗi nhỏ, `/flow-setup` là một nơi chọn luồng (★ trưởng nhóm + preset, hoặc một workflow).
**Xem lại nếu**: trưởng nhóm lạm dụng task review / test (xem `runs` theo mục tiêu), hoặc kiểm tra cuối fail mà
người sửa (trưởng nhóm, phiên mới) khó tìm thay đổi gây lỗi — khi đó giao cho tác giả task song song cuối cùng.

## 20. Mã thoát khác 0 nhưng output có dòng `SUMMARY:` → task xong

**Lý do**: `opencode run` 2.0 thoát mã 1 sau câu trả lời đầy đủ khi một lần Web Search bị huỷ giữa phiên (thử
24/10/2026, opencode 2.0.32: trả lời "DONE" vẫn mã 1, kể cả khi cho phép `websearch`) — task bị ghi "Thoát với mã 1"
dù code xong, test qua, và bỏ qua giao việc chéo / kiểm tra sau task. `SUMMARY:` là phần cuối theo giao thức nên có nó
tức agent đã làm tới cùng: `_classify` chỉ coi mã khác 0 là lỗi khi không có dòng *bắt đầu* bằng `SUMMARY:` trong
6000 ký tự cuối (prompt codex in lại chỉ nhắc `SUMMARY:` giữa dòng). Áp cho mọi CLI thay vì riêng opencode; lỗi thật
xảy ra sau SUMMARY vẫn bị lệnh kiểm tra bắt. Mẫu hết hạn mức / quá tải / thiếu quyền vẫn xét trước như cũ.
**Xem lại nếu**: opencode thoát đúng mã 0 khi chỉ một tool lỗi, hoặc gặp CLI in SUMMARY rồi mới hỏng thật.

## 21. Skill: thư viện chung của đội, gửi kèm prompt, trưởng nhóm gắn + `$tên`

**Lý do**: mọi CLI đều theo chuẩn Agent Skills nhưng mỗi CLI đọc một thư mục riêng (kiểm trên binary/log thật
24/10/2026: claude `~/.claude/skills`, codex `~/.codex/skills` + `~/.agents/skills`, agy `~/.gemini/antigravity/skills`,
grok `~/.grok/skills` + `~/.claude/skills`, opencode `~/.config/opencode/skills` + `~/.claude/skills`; trong repo
`.claude/skills` / `.agents/skills`…) — cùng một đội mà mỗi thành viên thấy một bộ, trưởng nhóm không biết, agent tuỳ
chỉnh không có. ateam gom mọi nguồn thành một danh mục và **gửi kèm nội dung skill ở đầu prompt** như `/rules` (DECISIONS
#15): agent nào cũng nhận cùng một bản, không ghi vào thư mục cấu hình của CLI. Trưởng nhóm chỉ nhận tên + mô tả các
skill đang bật lúc lập kế hoạch (khoảng 50–80 token mỗi skill) và gắn bằng `"skills"` — chỉ nhận skill đang bật
hoặc gọi bằng `$tên` (claude tự biết skill trong `~/.claude/skills`, ghi tên skill đang tắt thì ateam bỏ và ghi log); thành viên chỉ nhận nội dung
skill được gắn — không gửi danh sách cho thành viên / review / `/grill` / chat. Skill trong thư mục CLI mặc định *tắt*
(máy người dùng có ~43 skill, bật hết thì mỗi kế hoạch tốn vài nghìn token); `$tên` dùng được mọi skill. `$tên` trong mục
tiêu gắn cố định vào mọi task code (luật, không để LLM chọn). Thư viện riêng `~/.config/ateam/skills` (không CLI nào tự
đọc → không nạp trùng). ✨ AI viết skill chỉ điền form để người dùng duyệt; skill do AI viết bằng tiếng Anh như `/init`.
Người dùng chọn cách này (24/10/2026).
**Xem lại nếu**: người dùng muốn skill có tác dụng cả khi mở CLI ngoài ateam (thêm nút "Cài cho CLI": symlink vào thư
mục của từng CLI), agent không đọc được file phụ của skill nằm ngoài worktree (thêm `--add-dir` cho claude), hoặc danh
sách gửi trưởng nhóm quá dài (lọc theo mục tiêu).

## 22. Workflow: bước ⏸ duyệt dùng lại khung hỏi đáp; workflow và luồng mặc định theo dự án

**Lý do**: workflow chạy một mạch nên không có chỗ xem lại thiết kế trước khi code. Bước duyệt là một *loại task*
(`gate`) chứ không phải cơ chế mới: dùng lại bộ lập lịch (chờ phụ thuộc, bị chặn, `/retry`), trạng thái `asking`, khung
hỏi đáp TUI/web, thông báo và "Cần bạn" của `<<<ASK>>>` — không thêm cột DB, không gọi agent (không tốn token). Góp ý
cho các bước nó chờ làm lại trong cùng phiên (agent nhớ việc đã làm) rồi hỏi lại; Dừng kết thúc mục tiêu không review
(người dùng đã quyết). Kế hoạch của trưởng nhóm không có bước duyệt: đã có `approve_plan`. Workflow riêng dự án lưu
ngoài repo (`~/.config/ateam/workflows/<dự án>.json`) như rule / skill-sets (#15, #21); ai cần chia sẻ qua git vẫn viết
`[workflows.*]` trong `.ateam/config.toml`. Luồng mặc định (`default_workflow`) chuyển từ `state.json` chung sang
`.ateam/state.json` cho khớp preset chất lượng cùng popup; dự án chưa chọn đọc giá trị chung cũ. Skill của bước dùng
`$tên` trong prompt (đã chạy được) thay vì thêm khoá TOML. Người dùng chọn các mục này (24/10/2026).
**Xem lại nếu**: người dùng muốn góp ý ở bước duyệt chạy lại cả nhánh song song đã dùng kết quả cũ, hoặc muốn chia sẻ
workflow riêng dự án cho người khác (khi đó lưu trong repo).

## 23. ⌨ Shell ở tab Terminal là shell rời của `GridHub`, không mở rộng `ShellManager`

**Lý do**: lệnh `!` là job chạy nền — cần bỏ mã ANSI để đọc log, bắt port, ghi `sh<id>.log`, ↻ chạy lại; shell tương
tác cần pty hai chiều, gửi phím, đổi kích thước, giả lập terminal và phát lại màn hình cho tab mới — đúng thứ `GridHub`
đã có cho Lưới (TUI + mọi tab web dùng chung). Shell rời nằm ngoài `layout` để Lưới không đổi và `grid.json` không
lưu shell (pty không sống qua lần tắt ateam). Shell ở worktree của task dùng worktree riêng `sh-t{id}` trên nhánh
task (worktree lúc chạy đã gỡ khi task xong); git không cho xoá / checkout lại nhánh đang mở ở worktree khác nên
merge / từ chối / chạy lại đóng shell và gỡ worktree trước — merge thì commit phần sửa tay vào nhánh để không mất.
Người dùng chọn vị trí (cột trái, cạnh lệnh `!`), tự mở shell lần đầu vào tab, `/term`, ⌨ Chạy trong shell, shell ở
worktree task (25/10/2026).
**Xem lại nếu**: muốn shell còn lại sau khi mở lại ateam (cần tmux / tiến trình nền riêng), hoặc chuyển shell sang Lưới.

## 24. Vá asyncio ≤ 3.11 khi huỷ lúc đang tạo tiến trình con, thay vì né ở từng chỗ gọi

**Lý do**: đóng vòng lặp (`asyncio.run`, aiohttp, Textual) huỷ mọi task cùng lúc, kể cả task `_connect_pipes` nội bộ
của transport. Asyncio đóng transport (kill tiến trình) rồi chờ `transp._wait()`, nhưng Python 3.11 chỉ trả kết quả cho
người chờ khi mọi pipe đã nối và đã đóng; pipe chưa kịp nối thì chờ mãi. Gặp thật ở checkpoint (`git` chạy nền ngay
sau khi gửi mục tiêu): test `test_web_input_mode_runs_custom_workflow` treo, tắt `ateam web`/TUI cũng có thể treo. Lỗi
nằm trong thư viện chuẩn nên mọi `create_subprocess_exec` có pipe đều dính; shield ở chỗ gọi không cứu được vì lúc
đóng vòng lặp task bên trong cũng bị huỷ. `ateam/aiofix.py` bọc `BaseSubprocessTransport._process_exited`: transport đã
đóng, còn pipe chưa nối → trả mã thoát cho người chờ luôn. Trường hợp bình thường (transport chưa đóng) giữ nguyên;
bản Python đã sửa thì không còn người chờ nên bản vá không làm gì (10/12/2026).
**Xem lại nếu**: bỏ hỗ trợ Python ≤ 3.11, hoặc thuộc tính nội bộ (`_exit_waiters`, `_pipes`, `_closed`) đổi tên.

## 25. Lưới: lọc trả lời truy vấn terminal ở `GridHub.write`, mỗi truy vấn đúng một trả lời

**Lý do**: CLI (Claude Code, Codex/crossterm…) hỏi terminal — vị trí con trỏ (`CSI 6n`), thuộc tính thiết bị
(`CSI c`), màu nền (`OSC 11;?`), cờ bàn phím kitty (`CSI ?u`)… Mỗi trình xem của một ô (mọi tab web, cả điện thoại;
TUI) là một terminal riêng và đều tự trả lời, kể cả khi phát lại bộ đệm cũ (mở lại tab, WebSocket nối lại sau khi máy
ngủ) — xterm.js / `vterm` trả lời lại mọi truy vấn trong output cũ. Trả lời thừa đến lúc CLI không chờ thì bị coi là
phím gõ: ô nhập hiện `[?1;2c`, `]11;rgb:…`; bật "gửi tới tất cả" thì còn bị đẩy sang mọi ô. Trình duyệt không phân
biệt được trả lời tự động với phím gõ (`onData` gộp cả hai), nên server đếm truy vấn trong output (`grid.Queries`) và
chỉ cho qua một trả lời cho mỗi truy vấn còn mới (≤ `REPORT_TTL` giây), chỉ về ô đã hỏi. Không chặn ở trình duyệt
(chỉ ô đang focus trả lời) vì CLI chờ trả lời sẽ treo / báo lỗi khi ô không focus (23/12/2026).
**Xem lại nếu**: CLI dùng truy vấn mới mà `_REPORTS` chưa nhận (trả lời đi qua như phím gõ — vô hại như trước), hoặc
phím có mã trùng trả lời (Shift+F3 = `CSI 1;2R` giống vị trí con trỏ) bị nuốt.
