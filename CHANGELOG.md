# Changelog

## 0.65.0 — 29/12/2026

### 📁 Chọn thư mục khi mở terminal / agent ở Lưới

- Popup **＋ Thêm agent** của tab 🔲 Lưới (TUI + web) có ô **Thư mục**: bấm nhanh thư mục dự án, thư mục từng mở ở
  Lưới, dự án gần đây — hoặc gõ đường dẫn (`~/code/app`, `./packages/web`, `../app-khac`; Tab đi vào thư mục con) để
  mở ⌨ terminal hay agent ở repo khác. Tiêu đề ô hiện `📁 thư mục`; thư mục lưu trong `.ateam/grid.json` nên mở lại
  ateam vẫn đúng chỗ.
- Agent mở ở thư mục ngoài dự án luôn chạy phiên mới (phiên gần nhất thuộc dự án này, không `--resume` được ở đó);
  popup báo trước và xem trước lệnh `cd … && claude`.

## 0.64.3 — 23/12/2026

- **Hết ký tự lạ trong ô 🔲 Lưới** (kiểu `[?1;2c`, `]11;rgb:…`, `[12;5R`): CLI hỏi terminal (vị trí con trỏ, thuộc
  tính thiết bị, màu nền…) và mọi trình xem của ô (từng tab web, điện thoại, TUI) đều tự trả lời, kể cả khi phát lại
  bộ đệm lúc mở lại tab hay nối lại sau khi máy ngủ — trả lời thừa bị CLI coi là phím gõ. Nay mỗi truy vấn chỉ nhận một
  trả lời, gửi về đúng ô đã hỏi (không còn bị "gửi tới tất cả" đẩy sang ô khác); trả lời thừa hoặc quá hạn bị bỏ.

## 0.64.2 — 10/12/2026

- **Không còn treo khi tắt app ngay sau khi gửi mục tiêu** (Python 3.11): lỗi của asyncio — huỷ đúng lúc đang tạo
  tiến trình con (vd `git` chụp điểm khôi phục) thì chờ mãi. ateam vá lỗi này khi khởi động; test
  `test_web_input_mode_runs_custom_workflow` hết treo.

## 0.64.1 — 10/12/2026

### Cập nhật theo claude 2.1.337, agy 1.5.27, opencode 2.5.0

- **agy**: `agy models` bản mới in dòng "Fetching available models..." trước danh sách — ateam từng nhận nhầm
  "Fetching" là một model; nay bỏ qua dòng tiến trình. Đọc được định dạng mới `tên<TAB>Tên hiển thị`.
- **OpenCode**: model mặc định `xai/grok-build-0.1` không còn trong catalog của opencode 2.5 → để trống (dùng model
  mặc định của opencode; chọn khác bằng `/model opencode`). `CONFIG_VERSION` lên 11: file cấu hình cũ được sao lưu và
  thay mới.
- **Claude**: gợi ý model có thêm alias `fable` và `claude-fable-5-2`.

## 0.64.0 — 09/12/2026

### Nhờ agent làm việc Git, mở vào thẳng Lưới, chuyển dự án nhanh

- **Popover Git: 🤖 Nhờ agent làm việc Git** (web, nút 🤖 hoặc phím `a` trong popover 🌿): chọn agent, gõ yêu cầu hoặc
  bấm mẫu (rebase lên main, gộp commit chưa push, tách / sửa message commit cuối, gỡ xung đột, dọn nhánh đã merge…);
  output chạy ngay trong popover, nhắn tiếp cùng phiên CLI. Trước mỗi lượt lưu HEAD vào `refs/ateam/before-agent`
  để quay lại; chặn khi đang có task chạy, ẩn ở chế độ chỉ xem.
- **Web mở vào thẳng tab 🔲 Lưới** (trước là Bảng việc); trang Lưới bỏ ô nhập trưởng nhóm (gõ `/` ngoài ô terminal
  vẫn mở tạm). ⛶ Toàn màn hình giữ thanh bên dạng cột icon (thấy vòng hạn mức), thoát ra trả lại trạng thái cũ.
- **Chuyển dự án khi thanh bên thu gọn**: ô chữ viết tắt dự án (vd `AT`) dưới nút thu gọn mở bảng chọn dự án;
  phím **Alt+O** mở bảng chọn ở mọi chế độ.

## 0.63.0 — 19/11/2026

### Link Pull Request / Merge Request sau khi push

- **Link Pull Request / Merge Request sau khi push** (web + TUI): push nhánh lên GitHub, GitLab, Bitbucket thì toast có
  nút 🔗 Tạo Pull Request / Merge Request; tab Git và nút nổi 🌿 giữ chip link tới khi đổi nhánh; TUI có nút 🔗 PR và
  lệnh `/pr`. Link lấy từ output của máy chủ (GitLab "Xem Merge Request" khi MR đã có), không thì dựng từ URL remote.

### Sửa lỗi

- Hạn mức: giờ hồi của Claude in múi giờ `Asia/Saigon` không còn bị lệch trên máy có tzdata mới (chỉ còn `Asia/Ho_Chi_Minh`).

## 0.62.0 — 11/11/2026

### UI/UX giai đoạn 5: điện thoại và máy tính bảng (web)

- Rà ở 390px và 768px: không còn tràn ngang; tiêu đề trang không bị bẻ dòng, nút hành động đầu trang xuống dòng gọn,
  dòng cuối trang cuộn lên khỏi cột nút nổi, nút dài ở Agents tự xuống dòng.
- Tab Git trên màn hẹp cuộn cả trang (danh sách file không bị ép còn 1–2 dòng bởi ô commit).
- Thiết bị cảm ứng: nút, ô chọn, mục điều hướng cao ≥ 34px; ẩn gợi ý phím Enter / Shift+Enter ở ô nhập.

### UI/UX giai đoạn 4: đồng bộ TUI với web

- **TUI**: thanh bên dùng cùng tên nhóm và thứ tự với web — Điều phối / Mã nguồn / Cá nhân / Báo cáo (Thống kê đứng
  riêng ở "Báo cáo"); thêm mục **Skills** (bấm mở popup `/skills`).
- **Web**: gợi ý phím ở chân trang sửa lại cho đúng — Ctrl+K là bảng lệnh (không phải ô nhập).
- `tests/test_ui_parity.py` bắt thanh bên TUI và web lệch nhau; `docs/DEVELOPMENT.md` ghi quy ước chung (điều hướng,
  nút chính / phụ / nguy hiểm, màu trạng thái, cỡ chữ).

### UI/UX giai đoạn 3: luồng chính (web)

- **Chi tiết task ghim cạnh danh sách** ở màn ≥1680px: ngăn chi tiết không còn đè lên bảng việc, đọc log và nhìn danh
  task cùng lúc (bảng việc xếp như màn hẹp, khung Tổng quan xuống dưới). Màn nhỏ hơn giữ ngăn kéo như cũ.
- **Ô nhập mục tiêu chỉ hiện ở trang dùng nó**: Git, To-do, Ghi chú, API, Thống kê, Code ẩn ô nhập (thêm khoảng
  80px chiều cao); nút nổi dồn xuống. Gõ `/` ngoài ô nhập mở lại ô nhập với `/` (lệnh nhanh), gửi hoặc rời ô trống
  thì ẩn lại; nút "tiếp tục" ở Thống kê cũng mở lại tạm.

### UI/UX giai đoạn 2: dễ đọc và nhất quán

- **Web**: chữ không còn nhỏ hơn 11px (10 → 11, 11 → 12, 12.5 → 13; chỉ còn số trên huy hiệu và vòng hạn mức nhỏ hơn),
  còn 5 cỡ chính 11 / 12 / 13 / 14 / 16; viền focus cho mọi nút, ô nhập, liên kết khi dùng bàn phím;
  `aria-current` cho mục điều hướng đang mở.
- **TUI**: tab Agents mỗi agent rảnh còn 3 dòng (trước 5): model và effort một dòng `model: sonnet ▾  effort: max ▾`,
  bấm mở bảng chọn; phóng to agent (F7) vẫn liệt kê đủ và bấm một mục là đổi ngay. Thanh trạng thái thêm phím riêng
  của tab đang mở (Bảng việc: `n` giao task, `g` nhóm; Agents: `F7` chat riêng) khi còn chỗ.

### UI/UX giai đoạn 1: sửa lỗi hiển thị

- **Web**: nút nổi Git / To-do / lofi không còn che nút hành động ở cuối trang (view chừa lề phải 68px) và ẩn khi
  ngăn chi tiết task đang mở; thanh bên cuộn phần điều hướng riêng nên hạn mức và "Đã kết nối" luôn thấy ở chân.
- **TUI**: chữ cột Task cắt theo bề rộng bảng (có …) thay vì đẩy ra thanh cuộn ngang; nhóm 📌 Ngoài kế hoạch
  rỗng không còn chiếm một dòng.

## 0.61.0 — 03/11/2026

- **🌿 Nút nổi Git (web)** — nút tròn ngay trên nút ✅ To-do (Alt+G), số trên nút là file thay đổi, nhãn ↑/↓ khi lệch
  remote, đỏ khi đang xung đột. Bấm mở popover: tên nhánh + Fetch / Pull / Push, tick từng file để stage (+/− dòng,
  Δ diff, ↶ bỏ thay đổi), ô commit có ✨ AI viết, amend, `--no-verify`, menu ▾ (Commit & Push, Commit --no-verify,
  Stage tất cả rồi commit, AI viết rồi commit). Bấm tên nhánh: tìm / chuyển / tạo nhánh (chọn nhánh gốc); có thay đổi
  chưa commit thì chọn *Mang theo* hoặc *Stash rồi chuyển*. Điện thoại: bottom sheet. Nút lofi dời lên trên nút Git.

## 0.60.0 — 01/11/2026

- **🛰 Tab API trong TUI** — bản rút gọn của trang API trên web, cùng collection `.ateam/api/` (tab sau Terminal,
  Alt+8): danh sách request, method + URL (Enter gửi), Params / Headers / Body / Auth / Kiểm tra, response JSON tô màu
  kèm kết quả assert, ▶ Chạy hết, 🛠 giao trưởng nhóm sửa; tự lưu như Ghi chú. Bảng khoá–giá trị viết thành dòng chữ
  (`khoá=giá trị`, `Khoá: giá trị`, `#` đầu dòng = tắt). Phím tắt đổi: To-do Alt+9, Ghi chú Alt+0, Thống kê qua
  Ctrl+T / thanh bên.
- **⇪ Nhập Postman / OpenAPI** — nút *⇪ Nhập* (web) nhận lệnh curl, file JSON collection Postman v2.1 (giữ thư mục, auth
  kế thừa, assert mã status từ script test) hoặc đặc tả OpenAPI 3 / Swagger 2 (thư mục theo tag, body ví dụ dựng từ
  schema, route có security gắn sẵn Bearer `{{token}}`); từ terminal: `ateam api import <file>`.
- **`/api`** mở tab API; `/api run [collection] [môi trường]` chạy cả collection ngay trong app.

## 0.59.0 — 01/11/2026

- **🛰 API — gọi thử HTTP kiểu Postman ngay trong `ateam web`** — soạn request (method, URL, params, headers,
  body JSON/form/raw, Bearer/Basic), gửi bằng ⌘/Ctrl+Enter, xem response (JSON tô màu, headers, thời gian, kích
  thước). Collection lưu ở `.ateam/api/<tên>.json` — commit được để chia sẻ với đồng đội (`.ateam/.gitignore` giờ
  chừa `api/`); tự lưu khi sửa. Biến `{{tên}}` theo collection / môi trường (`.ateam/api/env/`) / secret (ngoài repo,
  không bao giờ hiện lại hay lọt vào lịch sử, curl, prompt); URL bắt đầu bằng `/` nối sau `{{base_url}}`, gợi ý từ
  port dev server đang chạy ở tab Terminal. Nhập curl, copy curl, lịch sử 50 lần gửi gần nhất.
- **Assert & nối chuỗi request** — mỗi dòng một điều kiện (`status == 200`, `json $.items.length >= 1`,
  `header content-type contains json`, `time < 500`…); `token = json $.data.token` lấy biến từ response cho request sau.
  *▶ Chạy hết* chạy cả collection.
- **✨ Quét code sinh request** — agent đọc route trong repo (FastAPI, Express, Laravel, Spring…), đề xuất request
  sẵn sàng gửi; bạn chọn request nào thêm vào collection.
- **🛠 Giao agent sửa** — request lỗi hoặc assert sai: một nút tạo task kèm request, response, assert sai và log dev
  server (đã che secret).
- **`ateam api run [collection] [--env x] [--only tên]`** — chạy collection từ terminal, thoát mã 1 khi có lỗi;
  *✅ Chạy sau mỗi task* đặt nó làm lệnh kiểm tra (`/verify`) để task làm hỏng API tự được giao sửa.
  TUI chưa có tab API (sẽ có ở bản sau).

## 0.58.0 — 27/10/2026

- **🌐 Public một cổng local qua Cloudflare Tunnel** (web + TUI) — nút 🌐 cạnh cổng lệnh `!` in ra ở tab Terminal, hoặc
  `/share 3000` cho cổng bất kỳ đang chạy trên máy: ateam chạy `cloudflared` quick tunnel (không cần tài khoản) và
  hiện link `https://….trycloudflare.com` kèm mã QR (web) / tự chép (TUI). Lần đầu mỗi phiên hỏi lại vì ai có link
  đều vào được. `/share` liệt kê, `/share stop [cổng]` dừng; đóng ateam là tunnel tắt theo. Không mở app:
  `ateam share 3000`.

## 0.57.1 — 27/10/2026

- **Tab 📝 Code: tạo thư mục mới và kéo đổi độ rộng cột file** (web + TUI). Nút ＋ Thư mục cạnh ＋ File mới, menu chuột
  phải *Thư mục mới ở đây…*, `>Thư mục mới` trong palette; cây file giờ hiện cả thư mục rỗng (git không liệt kê thư
  mục rỗng nên trước đây không thấy).
- Kéo mép giữa cột file và editor để đổi độ rộng, bấm đúp về mặc định, độ rộng được nhớ (web: theo trình duyệt; TUI:
  `state.json`). TUI thêm `<` `>` `=` ở danh sách file và `:files 40` / `:files +4` / `:files =`.

## 0.57.0 — 26/10/2026

- **⏰ Hẹn giờ chạy mục tiêu** — `/schedule 22:30 <mục tiêu>`, `+45m`, `daily 08:00` (hằng ngày) hoặc `quota claude`
  (chạy khi claude còn / hồi hạn mức 5 giờ); thêm `/flow <tên>` sau giờ hẹn để chạy workflow. Kế hoạch của mục tiêu
  do lịch tạo tự duyệt để chạy được khi bạn vắng mặt. `/schedule` xem lịch, `/schedule rm <số>` huỷ; cũng có
  `ateam schedule`. Lịch chỉ chạy khi ateam đang mở (TUI, `ateam web`, `ateam run`).
- **↩ Điểm khôi phục và `/undo`** — trước khi mục tiêu chạy, ateam chụp lại dự án (kể cả file chưa commit) vào ref git
  riêng, không tạo commit. `/undo m12` đưa nhánh và thư mục về đúng lúc trước mục tiêu #12 sau khi hỏi lại kèm danh
  sách file sẽ đổi; `/undo redo` lấy lại. Không cho hoàn tác khi agent đang chạy; file bị `.gitignore` không đụng tới.
- **↪ `/handoff <từ> <tới> [yêu cầu]`** — chuyển cuộc chat với một agent sang agent khác (vd nhờ codex review lại việc
  claude vừa làm): agent mới nhận các lượt gần nhất kèm yêu cầu, mở cuộc chat mới. Web: nút ↪ trong popup chat.
- **Command palette toàn app** — F8 (TUI) / ⌘K, ⌘⇧P (web) ở mọi tab có cả lệnh `/…` của app: lệnh không cần tham số
  chạy ngay, lệnh cần tham số điền sẵn vào ô nhập.
- **F12 / Shift+F12 qua language server** ở tab Code (web + TUI) — đi tới định nghĩa và tìm chỗ dùng chính xác bằng
  pyright / basedpyright / pylsp, typescript-language-server, gopls, rust-analyzer, clangd nếu máy hoặc dự án có
  (ưu tiên bản trong `node_modules/.bin`, `.venv`); không có thì tìm theo tên như trước.
- **Git blame dòng hiện tại** — palette → *Git blame*: ai sửa dòng đang đứng, commit nào, bao lâu trước (cả khi đang
  sửa chưa lưu). Web: bật *blame ở thanh trạng thái* để luôn thấy blame dòng con trỏ.

## 0.56.1 — 26/10/2026

- **Hạn mức dạng vòng tròn khi thu gọn thanh bên (web)** — thay ô vuông màu bằng vòng tròn đồng tâm (ngoài 5h, trong
  tuần), giữa vòng là % cao nhất, dưới là 3 chữ đầu tên CLI: nhìn là biết đã dùng bao nhiêu, không cần rê chuột.

## 0.56.0 — 26/10/2026

- **Source Control ở tab Code (web)** — tab *Thay đổi* ở cột trái liệt kê file đã sửa (đã stage / chưa stage, danh
  sách hoặc cây) kèm stage, bỏ stage, bỏ thay đổi và ô commit (✨ AI viết). Bấm file mở **diff hai cột như VS Code**:
  cũ bên trái, mới bên phải và **sửa thẳng bên phải** rồi ⌘S lưu, nút → lấy lại từng đoạn cũ, F7 / ⇧F7 nhảy đoạn.
- **Tự khởi động lại sau `/update`** — gõ `/update` hoặc bấm *Cập nhật* trên thông báo bản mới: cài xong, TUI tự mở
  lại và `ateam web` tự chạy lại server (cùng cổng), mọi tab trình duyệt tự tải lại trang để dùng ngay bản mới. Đang
  có agent chạy thì hỏi trước (TUI: hộp xác nhận; web: thông báo kèm nút *↻ Khởi động lại*). Web qua Cloudflare
  Tunnel nhanh (URL đổi mỗi lần chạy) thì chỉ báo chạy lại tay.
- **■ Dừng ngay trên từng dòng ở tab Terminal (web)** — lệnh `!` / script / shell đang chạy có nút ■ dừng tại chỗ,
  không cần chọn dòng rồi tìm nút ở khung phải; shell dừng xong vẫn giữ trong danh sách để ↻ Mở lại.
- **Nút trong popup (web) có khe** — "Thôi | Lưu" và các hàng nút cuối popup không còn dính nhau, nút căn phải đúng chỗ.

## 0.55.0 — 26/10/2026

- **Breadcrumb ở tab Code (web)** — đường dẫn `src › services › paths.ts › tên hàm` trên editor như VS Code: bấm một
  đoạn xổ ra file / thư mục cùng cấp (thư mục mở rộng tại chỗ bằng chuột hoặc **→**/**←**, bấm file để mở), bấm đoạn
  symbol xổ ra danh sách hàm / class trong file. Đường dẫn và tên hàm chuyển từ thanh dưới lên breadcrumb.

## 0.54.1 — 25/10/2026

- **Ghi chú (web)** — nút nổi ✅ To-do không còn che nút *Xoá* ở chân trang ghi chú.

## 0.54.0 — 25/10/2026

- **⌨ Shell tương tác ở tab Terminal** (web + TUI) — terminal thật (zsh của bạn) ngay trong tab: vim, htop, ssh,
  lệnh hỏi đáp đều chạy. Vào tab lần đầu thì tự mở một shell, **＋** mở thêm; tải lại trang vẫn giữ output.
  `/term <lệnh>` chạy lệnh trong shell mới; *⌨ Chạy trong shell* trên lệnh `!` / script (TUI: phím `s`).
- **⌨ Shell ở worktree của task** — nút ở chi tiết task (web) hoặc `/term #12`: sửa tay, chạy test trên nhánh của
  task trước khi duyệt; ✓ Merge gồm cả phần bạn sửa.

## 0.53.0 — 25/10/2026

- **Workflow: bước ⏸ chờ bạn duyệt** — loại bước mới `gate` (mẫu *tinh-nang-duyet*: thiết kế → ⏸ bạn duyệt → code
  → review). Khi các bước trước xong, ateam hỏi bạn ở khung hỏi đáp (kèm thông báo): *Tiếp tục* chạy bước sau, *Dừng*
  kết thúc mục tiêu, gõ góp ý thì bước trước làm lại theo góp ý rồi hỏi lại. Bước sau vẫn nhận kết quả của bước trước
  bước duyệt (vd bản thiết kế).
- **🔀 Lưu mục tiêu thành workflow** — ở khung 📋 kế hoạch của mục tiêu đã xong (cạnh 💾 Lưu thành skill): trưởng nhóm
  khái quát các bước đã chạy thành workflow có `{goal}`, mở form điền sẵn để bạn sửa rồi lưu.
- **Workflow riêng theo dự án** — ô *Chỉ dùng cho dự án này* ở form workflow; trang Workflows đánh dấu 📁.
- **Luồng mặc định theo từng dự án** — chọn "gõ mục tiêu chạy workflow nào" ở dự án này không còn đổi theo ở dự án
  khác; dự án chưa chọn vẫn dùng lựa chọn cũ.
- **Form workflow (web) dễ sửa hơn** — ↑ ↓ đổi thứ tự, ＋ chèn bước giữa, *Sau bước* tự cập nhật khi chuyển / xoá
  bước, ô prompt nhiều dòng, cảnh báo ngay khi bước dùng agent đang tắt hoặc bước verify chưa có lệnh kiểm tra.
- **Trang Workflows** — nút ▶ Chạy (điền `/flow <tên>` vào ô nhập), tóm tắt thấy bước song song (`‖`), cảnh báo ⚠.
- **Skill trong bước workflow** — `$tên-skill` trong prompt bước gắn skill đó (chip 🧩 hiện ngay trên task nháp);
  ✨ Gợi ý workflow biết skill đang bật và tự chèn `$tên`.
- **Sửa: `/retry` bước đầu của một chuỗi không chạy lại các bước sau xa hơn** — vd workflow 3 bước lỗi ở bước 1,
  retry xong bước Review vẫn kẹt "bị chặn". Giờ mọi bước phía sau được xếp lại.
- Mẫu workflow hiện theo ngôn ngữ giao diện (tiếng Anh khi dùng `--lang en`).

## 0.52.0 — 24/10/2026

- **🧩 Skills — thư viện skill chung cho cả đội** — gom skill (chuẩn Agent Skills, thư mục có `SKILL.md`) từ thư mục của
  mọi CLI (claude, codex, antigravity, grok, opencode), trong repo và thư viện `~/.config/ateam/skills`, rồi gửi kèm
  prompt nên agent nào cũng nhận cùng một bản. Bật skill cho dự án = trưởng nhóm thấy khi lập kế hoạch và tự gắn vào
  task (chip 🧩); gõ `$tên-skill` trong mục tiêu, `/task` hay chat để dùng ngay. Trang 🧩 Skills trên web: xem, tạo /
  sửa / xoá, chép skill của CLI vào thư viện, ✨ AI viết skill theo mô tả hoặc 💾 lưu cách đội đã làm một mục tiêu thành
  skill, cài skill từ GitHub. TUI: `/skills` xem và bật/tắt. Không bật skill nào thì prompt và luồng cũ giữ nguyên.

## 0.51.0 — 24/10/2026

- **Web: xem ảnh ngay khi xem task / kế hoạch** — ảnh dán (`@.ateam/images/…`) hay đường dẫn ảnh trong prompt, kết quả
  của agent và đề bài hiện thành ảnh thu nhỏ ở tab Nội dung / Kết quả của task, khung 📋 xem kế hoạch và task nháp chờ
  duyệt; bấm để xem to, bấm tiếp để mở ảnh gốc. Chỉ ảnh trong dự án; ảnh không tồn tại tự ẩn.

## 0.50.3 — 24/10/2026

- **Web: "Cần bạn" không còn hiện task lỗi của kế hoạch đã hoàn thành** — trưởng nhóm đã chốt kế hoạch xong thì task
  lỗi / bị chặn trong đó không còn chờ bạn xử lý; diff chờ duyệt, xung đột và câu hỏi của agent vẫn hiện như cũ.

## 0.50.2 — 24/10/2026

- **Task không còn bị báo lỗi oan khi agent đã làm xong** — `opencode run` 2.0 thoát mã 1 dù đã trả lời đầy đủ nếu
  một lần Web Search bị huỷ giữa phiên; task hiện "Thoát với mã 1" và bỏ qua kiểm tra sau task. Giờ output có dòng
  `SUMMARY:` (agent đã làm tới cùng) thì task được tính là xong với mọi CLI.

## 0.50.1 — 24/10/2026

- **Web: terminal dễ đọc ở light mode** — tab 🔲 Lưới và "Mở trong terminal" dùng bảng màu ANSI riêng cho nền sáng và
  tự làm đậm chữ quá nhạt (màu code truecolor của Claude Code theo theme tối trước đây gần như vô hình). Đổi sáng/tối
  áp ngay cho terminal đang mở.

## 0.50.0 — 23/10/2026

- **TUI: ✨ AI trong editor như web** — tab 📝 Code: **Ctrl+E** (terminal coi Ctrl+I là Tab) gõ yêu cầu, chọn agent
  (nhớ lần trước); agent trả đoạn mới, popup hiện diff cũ / mới — Enter chấp nhận (chưa lưu, `u` hoàn tác), Esc bỏ.
  F8 → **✨ Giải thích**: agent giải thích đoạn chọn (chưa chọn: hàm đang đứng), câu trả lời trong popup.
- **Git: sửa kẹt Pull ↔ Push trên nhánh chưa có upstream** — nhánh local trùng tên nhánh trên remote nhưng chưa theo
  dõi nó: Pull đòi "Push trước", Push lại bị từ chối vì remote có commit khác. Giờ chọn `origin/x` sẽ gắn upstream cho
  nhánh `x` có sẵn, và Pull tự gắn upstream khi remote đã có nhánh cùng tên.

## 0.49.0 — 23/10/2026

- **TUI: giao nhanh task ngoài kế hoạch ngay trên bảng việc** — như ô ＋ ở nhóm 📌 trên web: dòng ＋ trên bảng task
  gồm ô nhập, chọn agent (nhớ agent lần trước, mặc định trưởng nhóm) và nút **Giao**; Enter là giao, ô giữ con trỏ để
  giao tiếp. Phím `n` trong bảng nhảy tới ô này.
- **TUI: Ctrl+W đóng file đang mở ở tab 📝 Code** — dùng được cả khi bật hay tắt phím vim; file chưa lưu thì chặn
  như `:q`. Trong ô nhập, Ctrl+W vẫn xoá chữ như cũ.

## 0.48.2 — 23/10/2026

- **Tab Code: thấy và sửa được file `.env`** — file `.env*` bị `.gitignore` (`.env`, `.env.local`, `api/.env`…) giờ hiện
  trong cây thư mục, palette mở nhanh và gợi ý `@file`. Các file bị ignore khác (`.DS_Store`, `node_modules/`…) vẫn ẩn.

## 0.48.1 — 22/10/2026

- **Sửa TUI sập lúc mở với theme ANSI** (`ansi-dark`, `ansi-light`): màu nền mục đang chọn ở thanh bên không hợp lệ
  (`ColorParseError`) nên TUI thoát ngay khi vẽ thanh bên.
- **Web: sửa Pop / Apply / Xoá stash treo toast "Đang chạy git"** — thao tác vẫn chạy xong nhưng toast quay mãi
  (Xoá còn không mở lại popup Stash).

## 0.48.0 — 22/10/2026

- **TUI: hạn mức 5 giờ / tuần như web** — chân thanh bên hiện % đã dùng của claude, codex, antigravity (mỗi khung lấy
  nhóm model dùng nhiều nhất, xanh / vàng / đỏ theo mức), ⟳ để hỏi lại ngay, bấm tên CLI sang tab 📊 Thống kê. Đầu tab
  Thống kê có đủ mọi khung kèm giờ hồi và lúc lấy số liệu. Chỉ hỏi CLI (mỗi phút) khi thanh bên hoặc tab Thống kê
  đang hiện.

## 0.47.0 — 22/10/2026

- **Web: mở từ điện thoại bằng một nút** — popup 📱 Điện thoại khi server chỉ nghe máy này có nút **↻ Chạy lại**
  cạnh hai lệnh (cùng Wi-Fi / Cloudflare Tunnel): server tự chạy lại ở chế độ từ xa, cùng cổng, trang tự đăng nhập
  lại và hiện mã QR (tunnel: chờ tới khi có URL rồi tự hiện). Agent đang chạy sẽ bị dừng — có hỏi trước; chưa cài
  `cloudflared` thì báo kèm lệnh cài.

## 0.46.0 — 22/10/2026

- **Báo khi có bản ateam mới** — mở TUI hoặc `ateam web` là kiểm tra ngầm (mất mạng thì im lặng; web để chạy lâu thì
  hỏi lại mỗi 6 giờ). Có bản mới: TUI hiện thông báo + ghi log hệ thống; web hiện toast có nút **Cập nhật** và
  `⬆ <bản mới>` ở chân thanh bên (bấm để chạy `/update`). Chỉ báo, không tự cài — agent đang chạy không bị ngắt. Bản cài
  từ mã nguồn được chỉ dẫn `git pull`. Tắt bằng `ATEAM_NO_UPDATE_CHECK=1`.
- **Web: mở folder ở cửa sổ mới** — popup Mở folder / dự án khác có nút ⧉ ở mỗi dòng (hoặc ⌘/Ctrl+Enter): dự án đó
  mở ở cửa sổ trình duyệt mới, dự án đang mở giữ nguyên. Server chạy thêm một `ateam web` cho dự án kia ở cổng kế
  tiếp (log ở `.ateam/web.log` của dự án đó); dự án đó đã mở ở `ateam web` khác thì dùng lại. Ctrl+C ở terminal dừng cả hai.

## 0.45.0 — 22/10/2026

- **Xoá từng task ngoài kế hoạch** — nút 🗑 Xoá trong popup task (web, có hỏi lại) và lệnh `/delete <task>` (TUI +
  web): xoá hẳn task khỏi bảng việc cùng file log và nhánh git. Task đang chạy phải huỷ trước, task chờ duyệt / xung
  đột phải merge hoặc bỏ trước, task còn task khác chờ thì không xoá (chúng sẽ bị chặn); task trong kế hoạch vẫn dọn
  theo mục tiêu (`/clear`).
- **CI xanh lại trên Ubuntu** — test thông báo của Lưới ở 0.44.0 chờ nhầm thông báo của ô khác khi đang bật "gửi tới tất cả".

## 0.44.0 — 22/10/2026

- **Lưới báo khi một ô cần bạn** — web hiện toast + âm thanh (và thông báo trình duyệt theo `/notify`) khi CLI trong
  ô Lưới gửi thông báo terminal (Claude Code xin quyền / chờ bạn, Codex xong lượt khi ô không được chọn; OSC 9,
  OSC 777, chuông BEL), hoặc — với CLI không tự báo — khi ô agent chạy một lượt rồi im 7 giây ("✅ … đã xong lượt").
  Báo tới mọi tab, kể cả tab không ở mục Lưới; không báo nếu bạn đang nhìn đúng ô đó; bấm thông báo nhảy tới ô.
  Ô agent chạy với `TERM_PROGRAM=iTerm.app` để Claude Code / Codex chịu gửi thông báo.
- **Âm "xong" (task ngoài kế hoạch, ô Lưới xong lượt) dài và to hơn** — 4 nốt đi lên (~2 giây) thay vì 2 nốt ngắn.

## 0.43.0 — 22/10/2026

- **Web báo khi task ngoài kế hoạch xong** — task giao tay (`/add`, `/task`, ô 💬) chạy xong có thông báo
  "✅ Task xong" và âm thanh riêng (nhẹ hơn âm mục tiêu hoàn thành); TUI có toast + chuông + thông báo hệ điều hành
  theo `/notify`.
- **Log web: khối `<<<ASK>>>` thành thẻ ❓ Hỏi bạn** — như thẻ Giao việc / Ghi chú: câu hỏi, lý do và các phương án
  (★ khuyên dùng), thay vì JSON thô.
- **Web mở dự án khác giữ đúng cổng** — chọn dự án khác (/open) từng làm server chạy lại ở cổng kế tiếp (8000 → 8001)
  trong khi trình duyệt cứ chờ cổng cũ; giờ giữ nguyên cổng và trang tự nạp lại. Trong lúc đổi, thanh trạng thái hiện
  "Đang mở dự án khác…", quá 20 giây chưa nối lại thì nhắc xem terminal. Ctrl+C rồi chạy lại `ateam web` ngay cũng không
  còn bị nhảy cổng.
- **Bảng ⚡ Vai trò ổn định hơn** — Huỷ/Lưu rồi bảng dựng lại liên tiếp không còn có thể làm app lỗi
  `NoMatches('SelectOverlay')`.

## 0.42.1 — 22/10/2026

- **TUI không còn lỗi khi đang dựng lại danh sách agent** — lưu bảng vai trò đúng lúc agent đang in log có thể làm
  app báo lỗi `NoMatches('.pane-log')`; giờ log tới ô chưa dựng xong được bỏ qua.
- **CI nhanh hơn** — test chạy song song (`pytest -n auto`, pytest-xdist); sửa ba test TUI hay hỏng trên máy CI chậm.

## 0.42.0 — 22/10/2026

- **Web: hạn mức 5 giờ / tuần dạng thanh tiến độ** — chân thanh bên luôn hiện % đã dùng của claude, codex, antigravity
  (vàng từ 70%, đỏ từ 90%), tự cập nhật mỗi phút hoặc bấm ⟳; trang Thống kê có chi tiết từng nhóm model và đếm ngược
  giờ hồi. Số liệu lấy như `/usage` (`claude -p /usage`, `agy -p /usage`, file phiên codex) — không gọi model.
  Grok không có lệnh nào in hạn mức nên không hiện.

## 0.41.1 — 22/10/2026

- **Log TUI không còn thành chữ dọc** — log ghi trong lúc bạn ở màn hình khác từng hiện mỗi ký tự một dòng khi quay
  lại; giờ được vẽ lại đúng bề rộng.
- **Rời tab Git không bị kéo về** — đang chọn danh sách file Git rồi bấm sang màn hình khác từng nhảy ngược về Git.

## 0.41.0 — 21/10/2026

- **TUI gọn và đẹp hơn** — thanh bên trái thay thanh tab khi terminal đủ rộng (≥ 120 cột): dự án + nhánh, các màn
  hình theo nhóm *Làm việc* / *Dự án* / *Của bạn* có số đếm, và trạng thái từng agent (bấm để chat riêng). **Ctrl+B**
  ẩn/hiện (nhớ cho lần sau), terminal hẹp tự trả lại thanh tab. Bỏ header và footer: thanh trạng thái duy nhất ở đáy
  có phím tắt chính; ô nhập một dòng trong khung bo tròn. Mỗi vùng (bảng việc, log, Git, Code, Terminal, Timeline)
  là một khung bo tròn có tiêu đề; nút thành chip một dòng (nút chính nền màu, nút xoá chữ đỏ) thay cho `[ … ]`;
  nhãn tab không còn emoji. Theme và ngôn ngữ đổi bằng `/theme`, `/lang`.

## 0.40.0 — 21/10/2026

- **Antigravity không còn "im lặng như treo"** — ateam chạy agy với `--output-format stream-json`: ô agent hiện từng
  bước agy đang làm (`▸ read_file src/a.py`, `▸ run_command npm test`…) thay vì trống tới khi xong; vòng sửa, `/retry`,
  chat và "Mở trong terminal" **tiếp tục đúng phiên** (`--conversation`) thay vì mở phiên mới đọc lại code; token của
  agy là số thật. Phiên agy không còn thì tự chạy lại với đủ ngữ cảnh. Tắt bằng `stream_args = []`.
- **Task không còn giới hạn thời gian** (mặc định `timeout = 0`): agy làm hơn 30 phút vẫn đang chạy tốt từng bị cắt ở
  1800 giây. Dừng tay bằng nút huỷ; trưởng nhóm vẫn có `lead_timeout` để chuyển agent dự phòng khi CLI treo lúc lập kế
  hoạch. Cấu hình nâng lên bản 10 — `config.toml` được thay (bản cũ sao lưu cạnh đó), agent tuỳ chỉnh đang để
  `timeout = 1800` (mặc định cũ) được bỏ giới hạn.
- **Bản tổng quan `/init` chỉ trưởng nhóm đọc**: trưởng nhóm ghi phần task cần (file, lệnh test, quy ước) vào prompt
  từng task thay vì mọi task đều kèm cả bản (tới ~3K token mỗi task).
- **`ateam web` nhiều dự án cùng lúc** (như mở nhiều terminal TUI): cổng 8000 đang bận thì tự dùng cổng trống kế tiếp
  (8001, 8002…) và in URL; `/open` giữ đúng cổng trình duyệt đang mở.

## 0.39.0 — 21/10/2026

- **Trưởng nhóm tự quyết khi nào viết test, khi nào review code; ateam tự kiểm tra cuối** — kế hoạch có thêm loại task
  (`"type"`: `code` / `review` / `verify`). Thay đổi hành vi thì test viết ngay trong task code; thay đổi rủi ro (bảo
  mật, dữ liệu, migration, API công khai…) hoặc lớn thì trưởng nhóm thêm task **review** cho agent khác tác giả —
  reviewer đọc diff, tự sửa lỗi nhỏ, lỗi lớn giao lại tác giả.
  - **Kiểm tra cuối**: có lệnh `/verify` và ≥2 task song song → ateam thêm một bước chạy lệnh kiểm tra *một lần* trên
    kết quả gộp (sau merge nếu dùng worktree); các task đó bỏ verify riêng, nên không còn fail giả do task song song
    thấy thay đổi dở của nhau. Bước này chạy lệnh ngay, không chờ suất agent; chỉ khi fail mới chờ trưởng nhóm sửa.
  - Review cuối biết task nào được kiểm tra cuối bao và kết quả ra sao (trước ghi "passed" cả khi chưa ai kiểm tra sau merge).
  - Task phân tích / thiết kế / review bàn giao tới ~40 dòng cho task sau (trước ~5 dòng).
- **Preset chất lượng** theo dự án, chọn ở `/flow-setup`: **Nhanh** (test khi rủi ro, không review, bỏ review cuối khi
  mọi thứ đều qua) · **Trưởng nhóm tự quyết** (mặc định) · **Chặt chẽ** (test và review bắt buộc). Khoá `quality` trong
  `.ateam/state.json` / config.
- **`/flow-setup` là một nơi chọn luồng**: ô đầu có **★ Trưởng nhóm lập kế hoạch** (kèm preset) hoặc một workflow.
  Workflow có cột **Loại** cho từng bước (code / review / verify); mẫu gọn hơn, ít lượt gọi agent hơn:
  `tinh-nang` = thiết kế → code + test → review, `sua-loi` = sửa (một phiên) → review; `*` chọn agent theo vai trò.
- Sửa: lưu workflow ở form Sửa (TUI) làm mất model từng bước; review cuối của mục tiêu theo workflow không có tổng quan dự án.

## 0.38.0 — 21/10/2026

- **Tab 📝 Code của TUI: danh sách file thành cây thư mục** — thư mục đứng trước file, nét `├ │ └`; Enter / `→` `l` mở
  thư mục, Enter / `←` `h` thu gọn, `←` trên file nhảy về thư mục cha; mở file nào thì cây tự mở tới file đó. Gõ vào ô
  lọc vẫn ra kết quả tìm phẳng như cũ; bỏ giới hạn 300 file.
- Sửa: mở tab Code hai lần liền có thể làm cột file trống (lượt nạp chỉ mục `@file` bị huỷ theo); dấu ● chưa lưu ở danh
  sách file cập nhật đúng.

## 0.37.1 — 21/10/2026

- **Popover To-do nổi** (web): tên việc hiện đủ và tự xuống hàng (trước bị cắt "…"); ưu tiên · tag · hạn xuống dòng dưới,
  không còn khe trống giữa ô tick và chữ. Nút nổi, nút mở tab / đóng dùng icon nét SVG thay emoji ✅ ↗ ✕.
- **Nút nhạc lofi**: icon nốt nhạc thay tai nghe (nút nổi và mục ở thanh bên).
- **Trang docs làm lại** theo phong cách terminal như `ateam web` (nền xám, góc vuông, chữ mono cho khung): hero và
  câu chữ viết lại, một gallery 8 màn theo luồng làm việc (mỗi màn chuyển terminal / web) thay cho hai gallery trùng
  nhau, tính năng gom 4 nhóm, mục "Có gì mới" tự lấy từ `CHANGELOG.md`, ảnh chụp mới theo UI hiện tại.
  Thêm **bản tiếng Anh** (`/en/`, nút VI / EN) với ảnh chụp app tiếng Anh (`site_shots.py --lang en`).
  Bảng xử lý sự cố chuyển sang README.

## 0.37.0 — 21/10/2026

- **Bảng việc nhóm theo kế hoạch** (web + TUI): thay cho bộ lọc "một kế hoạch / Tất cả" — trước đây chọn một kế hoạch
  là task giao tay biến mất, phải bấm lại Tất cả mới theo dõi được.
  - Web: chế độ **≡ Danh sách** (mặc định) — nhóm **📌 Ngoài kế hoạch** luôn trên cùng, có ô giao task cho agent ngay
    trong nhóm; mỗi kế hoạch một nhóm (trạng thái, tiến độ, 📋, ↪ Tiếp tục), kế hoạch đã xong tự thu gọn, bấm tiêu đề
    để thu/mở; chip **Tới nhanh**; cột phải **Tổng quan** + **Cần bạn** (chờ duyệt diff, lỗi, đang hỏi — kèm nút).
    **▦ Kanban** vẫn còn; lọc theo kế hoạch giữ cả task 📌 ngoài kế hoạch, thẻ ghi rõ 📌 / 🎯.
  - TUI: bảng task có dòng tiêu đề nhóm (📌 trên cùng, kế hoạch mới nhất trước); Enter thu/mở, `[` `]` nhảy nhóm, `n`
    giao task ngoài kế hoạch, `c` tiếp tục kế hoạch, `g` về bảng phẳng.

## 0.36.1 — 21/10/2026

- **Web: nút nổi ✅ To-do** ở góc dưới phải (mọi tab trừ To-do; badge số việc chưa xong, đỏ khi có việc quá hạn): bấm
  hiện popover việc chưa xong theo hạn — thêm nhanh (`#tag !cao @mai`), tick xong, bấm tên mở chi tiết ở tab To-do;
  Esc / bấm ra ngoài để đóng. Nút nhạc lofi dời lên trên nút này.

## 0.36.0 — 21/10/2026

TUI và web đồng bộ hơn:
- **Tab 🌿 Git**: số file thay đổi hiện ngay trên tab/mục Git (TUI + web); bấm vào file là mở diff (web, như Enter ở
  TUI); xem theo **cây thư mục** (nút 📁 Thư mục / phím `t`, nhớ lựa chọn) — thu/mở thư mục, stage / bỏ stage / bỏ thay
  đổi cả thư mục.
- **Tab 💻 Terminal**: script dự án (package.json, Makefile, lệnh gần đây) hiện ngay khi vào tab — web trước đây chỉ hiện
  khi bảng việc đổi; TUI có danh sách 📜 Script dự án, Enter/bấm để chạy.
- **Lưới TUI**: thêm ô terminal trống (nút ⌨ Terminal, mục đầu trong popup Thêm, `/grid :shell`) như web.
- `/focus`, `/chat`, `/grid` gợi ý tên agent như `/task` (`/grid` có thêm `:shell`) — TUI + web.
- **Tab 🤖 Agents của TUI giống trang web**: bảng ⚡ Vai trò sửa CLI · model · effort ngay trên tab (✓ Lưu / Huỷ), agent
  xếp theo vai trò, mỗi dòng có vai trò, nhãn trạng thái, nút 💬 Chat / ⌨ Terminal / ✎ Sửa / ✗ Xoá; agent tuỳ chỉnh chưa
  bật hiện mờ.
- **TUI nền xám đậm** thay nền ngả xanh/tím ở mọi theme tối (theo bảng màu web), giữ màu nhấn của theme.

## 0.35.1 — 21/10/2026

Sửa lỗi sau khi review toàn bộ tính năng chính:
- **Không còn nhận nhầm "hết hạn mức"**: câu trả lời ngắn mà thành công nhắc "rate limit", "quota", 429, 503 (task về
  rate limiting, lỗi ở dòng 503…) từng làm agent bị cho nghỉ 30 phút và task bị agent khác làm lại từ đầu. Lỗi lặp lại
  thật sự khớp mẫu hết hạn mức / quá tải chỉ xếp lại tối đa 5 lần.
- **Không mất cài đặt**: `state.json`, `custom.toml`, `.ateam/state.json` ghi nguyên tử — hai phiên (hai dự án, TUI +
  `ateam goal`) đọc đúng lúc đang ghi từng có thể xoá sạch model/effort, agent bật/tắt, agent tuỳ chỉnh.
- **Thoát app không để CLI chạy mồ côi**: lượt trưởng nhóm (lập kế hoạch, review, /init…) và Ctrl+C ở `ateam goal`/`run`
  dừng luôn tiến trình agent.
- Web: `/init`, `/compact`, `/models … làm mới` không làm đứng cả tab trong lúc chạy.
- Tin chat / `/task` bắt đầu bằng "-" (gạch đầu dòng) không còn bị CLI hiểu là cờ.
- Tab Git: "Bỏ mọi thay đổi" bị chặn khi agent đang chạy task (như đổi nhánh / pull / stash).
- Kế hoạch có phụ thuộc vòng hay `depends_on` lạ không còn làm mục tiêu treo / lỗi; mục tiêu đã huỷ hết task không gọi
  review; dọn bảng việc xoá kèm nhánh `ateam/tN` còn sót; file mới lưu từ tab Code có quyền như file thường.
- **Nhanh hơn, ít token hơn**: viết commit message và giải thích code chạy effort low; vòng sửa lỗi test chỉ chạy lại test
  đang fail; `/init` dùng timeout của agent, không chép lại AGENTS.md, không gọi agent khi dự án không đổi; không gửi lại
  bản tổng quan trong phiên đã có; ghi chú dài của agent được cắt trong prompt.

## 0.35.0 — 21/10/2026

- **`/init`** (hoặc `ateam init --overview [trọng tâm]`): trưởng nhóm tìm hiểu dự án một lần, viết bản tổng quan
  `.ateam/project.md` (lệnh, thư mục → trách nhiệm, quy ước, bẫy). ateam gửi kèm nó khi lập kế hoạch, `/grill`, kế hoạch
  tiếp và mỗi task để agent đỡ đọc lại code — tiết kiệm token mỗi kế hoạch. Gõ `/init` lại để cập nhật theo các file đã
  đổi; app nhắc khi chưa có hoặc đã cũ (≥ 20 commit).

## 0.34.0 — 20/10/2026

Tab 📝 Code của `ateam web`:
- **✨ AI sửa inline (⌘I)**: chọn đoạn code, gõ yêu cầu, chọn agent — agent chỉ trả đoạn mới, editor hiện diff tại chỗ
  để **Chấp nhận / Bỏ** từng đoạn (hoặc cả lượt ⌘⏎ / Esc). **⌘⇧E** giải thích đoạn đang chọn ở khung bên phải.
- **Thấy ngay agent sửa gì**: dấu dòng thêm / sửa / xoá so với HEAD ở lề editor (bấm để xem đoạn cũ, hoàn tác đoạn
  đó), cây file hiện `M` / `U` / `A` / `C` và tự làm mới khi agent tạo file (nút ⟳), thanh dưới báo agent đang chạy.
- **Điều hướng**: palette `#` tìm hàm / class trong cả dự án, **F12** / ⌘+click đi tới định nghĩa, **⌥Tab** đổi
  file vừa dùng, tab **Outline**, bấm `› tên hàm` để mở `@`.
- **Soạn thảo**: **⇧⌥F** format bằng công cụ của dự án (ruff/black, prettier, gofmt, rustfmt, shfmt), format khi
  lưu, tự lưu (tắt mặc định), **⌘\\** chia đôi hai khung, xem ảnh và PDF ngay trong tab.
- **Menu chuột phải** trên cây file (mở bên phải, file mới ở đây, đổi tên / chuyển cả thư mục, xoá, chép đường dẫn,
  xem thay đổi git, tìm trong thư mục). Tải lại trang thì các file đang mở được mở lại.
- Sửa: "Lưu tất cả" bỏ qua file đã đổi trên đĩa mà không báo; ⌘S lưu hai lần gây báo xung đột giả; file ở tab
  khác đổi trên đĩa không được nạp lại; mất kết nối khi mở file không có thông báo.

`/usage` hiện đủ 4 CLI **claude, codex, agy, grok** (grok: lượt / token / chi phí hôm nay và 7 ngày), agent dùng chung
một CLI gộp một khối, CLI chưa cài / đang tắt có ghi chú; web hiện bảng và hạn mức ngay trong khung.

## 0.33.1 — 20/10/2026

- **Toast "đang chạy…" tới khi xong**: ✨ AI viết commit message, Commit (kể cả hook chạy lâu), Push / Pull / Fetch,
  AI giải xung đột, ✨ gợi ý workflow, lệnh `/commit` `/push` `/pull` gõ ở ô nhập… hiện toast có spinner, chỉ tắt khi
  có kết quả; nút đang chạy có spinner và bị khoá (không bấm hai lần). Nút Lưu ở wizard / vai trò / tuỳ chỉnh cũng vậy.
- **Tab web không còn bị đứng** khi AI đang viết commit hay đang push: gõ vào Lưới, terminal, bấm nút khác vẫn được.
- **TUI**: thanh trạng thái hiện `⠋ Đang push…` (commit, pull, merge, AI viết…) ở mọi tab tới khi thao tác xong.

## 0.33.0 — 20/10/2026

- **Trang 🤖 Agents chia hai block** (web): **⚡ Vai trò · model · effort** sửa ngay trên trang — mỗi vai trò chọn
  CLI → model → effort, kèm trạng thái và nút 💬 Chat / ⌨ của agent đang giữ vai trò; đổi gì là hiện Thôi / ✓ Lưu.
  Bên dưới là **Agent tuỳ chỉnh** (và agent ngoài vai trò). Bỏ nút mở popup; `/roles` vẫn mở popup như cũ.
- **Form workflow**: mỗi bước chọn **agent → model → effort** từ danh sách (theo CLI của agent) thay cho ô gõ effort tay.
  Sửa lỗi lưu form workflow làm mất model của bước (đặt ở popup Luồng mặc định).
- **🔲 Lưới**: thêm ô **⌨ Terminal trống** — shell của bạn trong thư mục dự án, không mở agent (nút trên thanh công
  cụ, gợi ý khi lưới trống, thẻ đầu popup Thêm agent).
- **Lưới lên ngay dưới Bảng việc** ở sidebar web và tab TUI (Alt+2 = Lưới; các tab sau lùi một số).

## 0.32.0 — 20/10/2026

- **Codex làm trưởng nhóm / thành viên ổn định hơn**: `codex exec` in lại cả prompt nên trước đây JSON mẫu bị bóc
  nhầm thành câu hỏi "..." ở /grill, và hiện cảnh báo giả "giao việc cho 'MEMBER_NAME'". Giờ ateam bỏ phần prompt in
  lại trước khi đọc kết quả, tự vá kế hoạch JSON thiếu dấu `]` cuối (lỗi "Trưởng nhóm không trả về kế hoạch JSON hợp lệ").
- **Máy chủ quá tải** (agy "high traffic… No capacity available", lỗi 503/529): agent chỉ nghỉ 3 phút, task chuyển
  sang agent dự phòng hoặc tự chạy lại — trước đây task lỗi "Thoát với mã 3".
- **`lead_timeout`** (`[limits]`, mặc định 600 giây): lượt trưởng nhóm treo quá lâu thì dừng và `lead_fallback` làm thay.
- **Huỷ lập kế hoạch đang chạy**: nút ✕ Huỷ (web, TUI) hoặc `/cancel m<số>`.
- **Đổi agent cho task lỗi / bị huỷ**: nút ⇄ Đổi agent (web, TUI) hoặc `/assign <task>` — chạy lại ngay với agent mới.
- `**SUMMARY:**` (agy viết markdown) không còn để lại `**` trong kết quả.

## 0.31.0 — 20/10/2026

- **Trang 🤖 Agents thay tab Đội** (web và TUI): danh sách gọn mọi agent kèm agent tuỳ chỉnh (thêm / sửa / xoá ngay
  tại đây), thay cho lưới ô log kiểu terminal. Chat riêng vẫn còn: web mở popup 💬 Chat, TUI bấm vào agent (F7) để
  mở log + ô chat, Esc về danh sách. Xem CLI thật của nhiều agent cùng lúc dùng tab 🔲 Lưới.
- **Tab Tuỳ chỉnh thành 🔀 Workflows**: chỉ còn workflow, Luồng mặc định và vai trò; agent tuỳ chỉnh chuyển sang
  trang Agents.
- Sidebar web xếp theo nhóm *Điều phối* (Bảng việc, Agents, Workflows) · *Mã nguồn* (Code, Git, Terminal, Lưới) ·
  *Cá nhân* (To-do, Ghi chú) · *Báo cáo* (Thống kê); tab TUI theo cùng thứ tự (Alt+số đổi theo).
- **Landing page** cập nhật: tab Agents, Workflows, To-do, Ghi chú, Lưới và ảnh chụp mới.

## 0.30.0 — 20/10/2026

- **✅ To-do thành trình quản lý việc** (web và TUI): **tag** có màu (lọc theo tag, popup **Quản lý tag** / `/tags`:
  thêm, đổi tên, đổi màu, gộp, xoá, đổi thứ tự), **hạn** (nhóm Quá hạn · Hôm nay · Tuần này · Sau này, lịch chọn ngày
  và giờ, việc quá hạn tô đỏ), **ưu tiên** và **mô tả markdown**. Ô thêm nhanh hiểu `#tag !cao @mai 17:00`, có gợi ý
  tag và xem trước. Web có ngăn chi tiết bên phải (sửa mọi trường, giao việc cho trưởng nhóm) và thẻ tổng quan;
  TUI có phím t/u/p/g/f/h/T và popup chi tiết. Trước đây To-do chỉ là danh sách chữ, không phân loại hay đặt hạn được.
- **🗒 Ghi chú** (tab mới ở web và TUI, `/notes [tiêu đề]`): ghi chú markdown theo dự án, dùng chung tag với To-do —
  ghim, tìm, soạn / xem trước / chia đôi, tự lưu khi gõ, hai nơi cùng sửa thì hỏi tải lại hay ghi đè; chọn dòng để
  tạo to-do hoặc gửi trưởng nhóm. Lưu ngoài repo như To-do (`~/.config/ateam/notes/`).
- TUI: Alt+0 tới tab thứ 10.

## 0.29.0 — 20/10/2026

- **Tab 🔲 Lưới (`/grid`) trên TUI và web**: chia màn hình thành lưới, mỗi ô là CLI tương tác thật của một agent
  (chọn model/effort, phiên mới hoặc tiếp tục phiên gần nhất). Kéo tiêu đề ô để đổi chỗ / đặt cạnh ô khác, 5 bố cục
  nhanh, web kéo khe đổi kích thước, TUI có chế độ sắp xếp bằng phím (F10); **⇉ Gửi tất cả** gõ cùng lúc vào nhiều ô.
  Bố cục lưu theo dự án (`.ateam/grid.json`). Trước đây mỗi lần chỉ mở được CLI của một agent (⌨ / `/term`).

## 0.28.0 — 20/10/2026

- **/grill gọn và chắc hơn**: các lượt hỏi tiếp đúng phiên trưởng nhóm (không khám phá lại dự án mỗi câu, lập kế
  hoạch sau đó nhớ những gì đã đọc); trưởng nhóm hỏi lại lúc lập kế hoạch thì chỉ hỏi điểm thiết yếu, tối đa 3 câu
  (trước đây chuyển sang phỏng vấn đầy đủ tới 15 câu); lỗi giữa chừng (không còn trưởng nhóm nào chạy được, JSON hỏng,
  tệp đính kèm quá lớn) hiện rõ kèm nút ↻ Hỏi tiếp thay vì khung trống; bỏ mục tiêu khi trưởng nhóm đang nghĩ thì dừng
  luôn tiến trình; "Để trưởng nhóm tự quyết" do ateam soạn câu trả lời theo khuyến nghị (như câu hỏi của agent);
  bấm "Đủ rồi" khi chưa trả lời câu nào thì lập kế hoạch luôn, không hỏi lại.
- Một `/grill` bỏ dở (đang lỗi / đang nghĩ) **không còn che câu hỏi của agent** (`<<<ASK>>>`) ở khung hỏi đáp và ô nhập.
- Web: sidebar thu gọn được (chỉ còn icon, nhớ theo trình duyệt); nhạc lofi thành nút tròn, bấm mới hiện popup điều
  khiển (nhạc vẫn phát khi đóng popup); `/continue t<id> …` và `/update` không tự bật ngăn chi tiết che bảng việc nữa
  — thông báo có nút **Xem**.

## 0.27.0 — 20/10/2026

- **Chọn luồng ngay cạnh ô nhập** (TUI: nút bên trái ô nhập hoặc **F4**; web: nút trong ô nhập): gõ mục tiêu sẽ do
  *trưởng nhóm lập kế hoạch* hay chạy thẳng một workflow (kể cả workflow tự tạo) — không cần gõ `/flow <tên>` nữa.
  Tab 🧩 Tuỳ chỉnh có nút **★ Đặt mặc định** / **☆ Bỏ mặc định** cho từng workflow. Trước đây chỉ đặt được qua popup
  ⚙ Luồng mặc định, khó tìm và khó đổi qua lại.
- Tab 🌿 Git có **↺ Bỏ tất cả** (phím `X`): bỏ mọi thay đổi đã stage lẫn chưa stage, xoá file chưa theo dõi — thư mục
  về đúng commit cuối; hỏi lại kèm số file, giữ file trong `.gitignore` (kể cả `.ateam/`), không chạy khi đang
  merge/rebase hoặc chưa có commit.
- Sau `/open`, tiến trình ateam chạy lại **ở đúng thư mục dự án mới**: trước đây nó giữ thư mục làm việc, `$PWD` (và
  `ATEAM_DB`/`ATEAM_ROOT` nếu có) của dự án cũ, nên terminal / CLI agent đọc `$PWD` thấy đường dẫn cũ. Mọi tiến trình
  con (task, chat, ⌨ terminal, tab Terminal) nhận `$PWD` đúng thư mục chạy — kể cả task trong worktree. Dữ liệu
  `/api/*` của web không được trình duyệt cache.

## 0.26.1 — 20/10/2026

- Sửa màn hình diff trên web bị lệch hàng (cả 2 cột lẫn 1 cột): class `.drow` của tab Thống kê trùng tên và ghi đè
  lưới của hàng diff. Chế độ 2 cột có thêm vạch ngăn giữa hai bên và nền cho cột số dòng.
- Popup **⎇ Nhánh** (TUI và web) có ô **lọc theo tên nhánh**; Enter chuyển sang nhánh khớp đầu tiên. Web chia nhóm
  nhánh local / remote, Esc xoá chữ lọc trước khi đóng.

## 0.26.0 — 20/10/2026

- **Giải quyết xung đột git** ở tab 🌿 Git (TUI và web), như VS Code:
  - Mở file xung đột (Enter / `r`, hoặc nút ⇄): từng khối `<<<<<<<` hiện *Hiện tại* và *Bên đến* (cả *Bản gốc* nếu
    dùng diff3) kèm vài dòng xung quanh, nút **Giữ hiện tại / Lấy bên đến / Giữ cả hai**. Hết khối thì file tự stage.
  - Lấy nguyên cả file một phía (cả khi một bên đã xoá file), sửa tay ở tab Code, **Đánh dấu đã xong**.
  - 🤖 **Nhờ agent** giải quyết một file hoặc mọi file xung đột — chạy như một lượt chat (xem ở tab Đội); agent không
    tự stage/commit để bạn xem lại trước.
  - **▶ Tiếp tục merge / rebase / cherry-pick / revert** khi đã hết xung đột.
- Lệnh git do ateam chạy không bao giờ mở trình soạn thảo (`GIT_EDITOR=true`), kể cả khi máy đặt sẵn `GIT_EDITOR`.

## 0.25.0 — 20/10/2026

- **Agent bớt lan man, chạy nhanh hơn** — viết lại prompt của trưởng nhóm và thành viên:
  - Lập kế hoạch: chỉ khám phá đủ để chia việc, **ít task nhất có thể** (một agent làm được thì 1 task), không tạo
    task riêng để test/review (ateam đã tự chạy `/verify` và review); prompt task ngắn: làm gì, ở đâu, xong khi nào.
  - Thành viên: làm thay đổi nhỏ nhất, không refactor/thêm tính năng ngoài yêu cầu, chỉ đọc file cần; biết các task
    song song của đồng đội để không làm chồng; đã đặt `/verify` thì chỉ chạy test liên quan (ateam tự chạy cả bộ sau
    đó); câu trả lời và `SUMMARY` ngắn (≤ ~5 dòng).
  - Review: trưởng nhóm **tiếp tục phiên lập kế hoạch** (nhớ code đã đọc, không khám phá lại dự án), tin vào kết quả
    task và trạng thái kiểm tra, chỉ giao thêm việc cho lỗi thật hoặc yêu cầu còn thiếu; vòng cuối không viết task mới.
- Token của lượt tiếp tục phiên Claude (`--resume`) không còn cộng nhầm lượt trước khi hai lượt sát nhau.

## 0.24.3 — 19/10/2026

- Sửa màn hình `/roles` khi catalog model tải xong trong lúc người dùng đang chọn: cập nhật các ô chọn tại chỗ,
  giữ model/effort vừa sửa và tránh lỗi `SelectOverlay`. Chờ dựng xong bước trước khi nạp danh sách mới.
- Thêm kiểm thử hoàn tất catalog đúng lúc đang sửa vai trò để bắt lỗi không ổn định trên CI Ubuntu Python 3.9.
  Kiểm thử xem diff chờ nội dung được dựng xong trước khi đọc, tránh lỗi khi máy chạy chậm.

## 0.24.2 — 19/10/2026

- Sửa lấy danh sách model và effort với OpenCode 2.x (đã kiểm tra catalog trên 2.0.32): thay `models --verbose`
  bằng `api model.list` có `location[directory]` đúng dự án, và truyền effort bằng `--model provider/model#effort`.
  OpenCode 1.x vẫn dùng `--verbose`/`--variant`; nhận diện phiên bản được dùng chung cho agent mặc định và
  agent tuỳ chỉnh mà không ghi lại cấu hình. `doctor` hiển thị cú pháp theo phiên bản đã cài.
- OpenCode 2.x làm mới catalog khi mở app dù đã có cache; API lỗi thì lấy danh sách bằng `models` và tạm dùng
  effort mặc định, không gửi mức chưa xác định. Nếu cả hai lệnh lỗi, giữ cache trước đó. Catalog chỉ lưu tên model
  và variant; không lưu/log cấu hình hoặc thông tin xác thực của provider.
- Sửa tham chiếu `@thư_mục` với OpenCode: giữ đường dẫn trong prompt thay vì gửi thư mục vào `-f`.
  OpenCode 2 kiểm tra giới hạn đính kèm 10 MiB trước khi chạy; web cũng chặn ảnh vượt mức khi đội dùng OpenCode 2.
- Sửa danh sách model Grok bị lẫn chữ `You` từ thông báo chưa đăng nhập; bỏ dữ liệu cache sai, giữ danh sách cũ
  nếu chỉ nhận thông báo lỗi và nhắc đăng nhập khi CLI trả danh mục mặc định.
- `doctor` kiểm tra cả cờ model, effort, phiên mới/tiếp tục, chế độ lập kế hoạch, terminal, models và usage bằng
  trợ giúp của đúng lệnh con. Báo rõ lệnh trợ giúp lỗi hoặc hết thời gian; dùng chung kết quả cho các agent cùng CLI.

## 0.24.1 — 18/10/2026

- Form thêm agent / chọn vai trò nhanh: danh sách model gộp từ mọi agent cùng CLI, kể cả agent tuỳ chỉnh. Trước đây
  chỉ lấy từ agent có sẵn (vd `opencode`) — agent đó đang tắt thì chưa từng hỏi `opencode models`, nên form chỉ hiện
  2 model trong danh mục dù agent tuỳ chỉnh chạy opencode đã có đủ danh sách thật.

## 0.24.0 — 18/10/2026

- **Trưởng nhóm hỏi lại khi lập kế hoạch**: gõ mục tiêu bình thường mà có điểm quan trọng chưa rõ (đổi cách làm,
  không tự tìm được trong code), trưởng nhóm hỏi bạn trước thay vì đoán — câu hỏi kèm phương án gợi ý hiện ở khung
  Hỏi đáp như `/grill` (TUI và web, có thông báo ❓); trả lời xong (hoặc "Đủ rồi") mới lập kế hoạch, kèm bản đặc tả
  đã chốt. Chi tiết nhỏ thì vẫn tự chọn mặc định. `ateam goal -y` không hỏi.

## 0.23.1 — 18/10/2026

- Tab 📝 Code: nút **＋ File mới** ngay ở cột danh sách file (TUI và web) — trước đây chỉ tạo được qua command palette
  (`>File mới`). Gõ đường dẫn có thư mục (`src/moi.py`) thì thư mục được tạo luôn. TUI: thêm `:new [đường/dẫn]`.

## 0.23.0 — 18/10/2026

- **Rule của dự án** (`/rules`, cả TUI và web — nút 📏 trên thanh trên): điều mọi agent phải tuân theo, như `AGENTS.md`
  của Codex hay `.agents/rules` của Antigravity. ateam gửi kèm ở đầu mỗi prompt — task, `/task`, chat, lập kế hoạch,
  review, `/grill`, commit message — nên agent nào cũng nhận, kể cả agent tuỳ chỉnh. Bật/tắt từng rule, chỉ áp dụng
  cho vài agent hoặc vai trò (vd chỉ trưởng nhóm), đổi thứ tự; `/rules <nội dung>` thêm nhanh. Lưu riêng máy này, ngoài
  repo. Chat đang tiếp tục phiên chỉ nhận lại rule khi bộ rule vừa đổi.
- Popup rule liệt kê các file rule CLI tự đọc có sẵn trong repo (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`,
  `.agents/rules`, `.claude/rules`, `.grok/rules`) kèm agent nào đọc — bấm để mở ở tab Code. Đã kiểm trên CLI thật:
  Claude Code 2.1.302 cũng tự đọc `AGENTS.md`.

## 0.22.0 — 18/10/2026

- **Mở folder / dự án khác** (`/open`, cả TUI và web), như *Open Folder / Open Recent* của VS Code: popup dự án
  mở gần đây (lọc theo tên), hoặc gõ đường dẫn với gợi ý thư mục con (Tab đi vào thư mục, Enter mở);
  `/open ~/code/app` mở thẳng. ateam mở lại ở dự án mới — web giữ nguyên địa chỉ, trang tự nạp lại. Web: bấm tên
  dự án góc trên bên trái; palette tab Code có lệnh `>Mở folder`. Hỏi trước khi có agent đang chạy hoặc file chưa
  lưu; không đổi được khi mở web từ xa (token chỉ cấp cho một dự án).

## 0.21.0 — 18/10/2026

- **Command palette ở tab 📝 Code** như VS Code, cả TUI và web:
  - **Ctrl+P** (web ⌘P, ở mọi tab): mở nhanh file — lọc mờ (`apppy` → `src/app.py`), file mở gần đây đứng đầu (dùng
    chung TUI ↔ web).
  - **`>`** (F8, web ⌘⇧P): lệnh — lưu tất cả, file mới, đổi tên / chuyển, xoá vào Thùng rác, xuống dòng mềm, số dòng,
    phím vim, chép đường dẫn kèm dòng, xem diff git của file, mở trong VS Code, tìm & thay trong dự án; gõ từ khoá
    tiếng Anh (`>wrap`, `>rename`) cũng khớp.
  - **`@`** (F9, web ⌘⇧O): tới hàm / class / heading; thanh editor hiện `› tên hàm` đang đứng.
  - **`:42`** tới dòng, **`/chữ`** liệt kê dòng có chữ đó trong file.
  - **Hỏi agent / giao task cho agent về file hoặc đoạn đang chọn**: agent nhận `@file (dòng a–b)` kèm câu hỏi.
- TUI: `:set wrap` / `:set nowrap` bật/tắt xuống dòng mềm.

## 0.20.4 — 18/10/2026

- **Chọn model / effort nhanh ngay trên ô agent** (tab Đội): web có hai hàng chip `model` và `effort` trên mỗi thẻ —
  bấm là đổi ngay (`↺` về mặc định, `…` mở danh sách đủ); TUI bấm thẳng vào tên model / mức effort trong tiêu đề ô
  (bấm `… +N` mở bảng chọn). Chip effort chỉ hiện mức model đang dùng hỗ trợ.

## 0.20.3 — 18/10/2026

Effort của từng agent được kiểm lại trên CLI thật (claude 2.1.302, codex 0.162.1, agy 1.4.2, grok 1.0.62,
opencode 1.19.3):

- **Sửa lỗi opencode**: dạng `--model provider/model#variant` (bản 0.17) giờ bị opencode báo "Unexpected server
  error" — chuyển sang cờ `--variant` (opencode đã có lại). Agent tuỳ chỉnh còn dạng cũ được tự đổi.
- **Sửa lỗi danh sách model codex** bị bóc thành rác (`ta`, `g`, `he`…) từ bản 0.19.2: `codex debug models` in JSON
  ~500KB trên một dòng mà ateam cắt dòng dài. Danh sách model đã lưu bởi bản cũ được bỏ và hỏi lại CLI.
- **Effort theo từng model**: ateam hỏi mức effort hợp lệ của từng model (codex `supported_reasoning_levels`, opencode
  `models --verbose`, agy theo tên `gemini-…-low/-medium/-high`); effort đang chọn không có ở model thì tự đổi sang
  mức gần nhất (vd deepseek-v4.1-flash không có `medium` → `high`) và ghi log. Gợi ý effort, bảng chọn, kế hoạch của
  trưởng nhóm đều theo model đang dùng.
- **antigravity**: model gemini hiện effort nằm trong tên (`gemini-4-argon · medium`), chọn effort thì đổi sang biến
  thể đúng; model claude-*-thinking không nhận effort (agy báo "--effort is not supported") nên ateam không gửi.
- Claude Code: thêm mức `xhigh`. Cấu hình mặc định lên bản 9 (file cũ được sao lưu).

## 0.20.2 — 18/10/2026

- Sửa: gõ tiếng Việt trong ô 💬 chat của từng agent (TUI) bị lỗi dấu / mất chữ — ô chat giờ dùng chung cách xử lý bộ gõ
  với ô nhập chính (ghép dấu NFC, Backspace của OpenKey/EVKey).
- **⛶ Phóng to 1 agent** để chat riêng cả màn hình: F7 (hoặc `/focus [agent]`, `/focus` trong ô chat, nút ⛶ trên web)
  chỉ giữ lại ô của agent đó; F7 / Esc / gõ lại để thu về lưới.

## 0.20.1 — 18/10/2026

- **Alt+1 … Alt+8** tới thẳng tab theo thứ tự (TUI và web; Mac: bật "Use Option as Meta" trong terminal). Thanh bên web
  hiện phím trong tooltip.
- Web dễ dùng bằng bàn phím / trình đọc màn hình hơn: nút ở thanh bên có nhãn kể cả khi màn hình hẹp chỉ còn icon; viền
  focus rõ cho mọi nút/thẻ bấm được.
- Trợ giúp (F1) có `/chat` và phím Alt+số.

## 0.20.0 — 18/10/2026

- **💬 Chat trực tiếp với từng agent** như gõ trong terminal của CLI đó: ô *Nhắn …* dưới mỗi ô agent ở tab Đội (TUI và
  web) hoặc `/chat <agent> [tin]`. Mỗi tin nối tiếp đúng phiên CLI của tin trước (`--resume`), chạy ở thư mục dự án,
  không chạy lệnh kiểm tra / worktree / giao việc chéo, không làm rối Bảng việc. `/new` bắt đầu cuộc mới.
- **⌨ Mở CLI thật của agent** (`/term` trong ô chat, nút ⌨ trên web): tiếp tục chính phiên chat trong giao diện tương
  tác của CLI — TUI tạm nhường terminal (thoát CLI là quay lại, task khác vẫn chạy); web mở cửa sổ terminal xterm.js
  (đổi cỡ theo cửa sổ, hàng phím Esc/Tab/Ctrl+C/↑↓ cho điện thoại).
- Web: ô agent ở tab Đội hiện phần cuối việc gần nhất ngay khi mở trang (trước đây trống tới khi có output mới).

## 0.19.3 — 18/10/2026

Nhanh và nhẹ hơn khi bảng việc lớn / agent in nhiều:

- **Web**: ảnh chụp bảng việc không còn mang prompt và kết quả của mọi task (có khi vài MB, gửi 2 lần/giây khi
  agent đang chạy) — ngăn chi tiết tải khi mở tab Prompt/Kết quả; dòng cuối của task đang chạy đi riêng trong một tin
  nhỏ. Dòng log gom 0,1 giây một lần thay vì một tin cho mỗi dòng; gửi song song cho các trình duyệt (điện thoại qua
  tunnel chậm không làm chậm máy khác).
- **Kanban web chỉ vẽ lại thẻ thay đổi** (không mất hover / chữ đang chọn); thẻ mục tiêu bỏ qua khi không đổi.
- **TUI**: ô agent ở tab Đội chưa mở không còn dồn log không giới hạn rồi đứng hình khi mở (và hết lỗi dòng bị
  lặp đôi sau khi đổi kích thước); bớt đọc DB lặp lại mỗi lượt vẽ; tab Thống kê chỉ dựng lại khi số liệu đổi.
- Bộ lập lịch bớt truy vấn mỗi 0,7 giây; SQLite có index cho các lọc thường dùng và không fsync từng lệnh;
  kiểm tra "đã cài CLI chưa" có nhớ tạm; tab Git web bớt một lần `git status` mỗi 3 giây; mở app chỉ đọc phần cuối
  log cũ; `system.log` tự xoay vòng khi quá 5 MB; tìm toàn dự án tính đầu dòng nhanh hơn.

## 0.19.2 — 18/10/2026

Sửa các lỗi tiềm ẩn có thể làm mất việc hoặc chạy trùng task:

- **Không còn nhận nhầm "hết hạn mức"**: câu trả lời ngắn mà có chữ như "I've reached the root cause" hay
  "thêm rate limiting" từng bị coi là hết hạn mức — task bị xếp lại, ở chế độ worktree nhánh đã làm xong bị xoá.
- **Worktree không mất việc khi commit lỗi**: pre-commit hook (husky, lint-staged) hay `commit.gpgsign` làm commit
  của task thất bại thì trước đây worktree vẫn bị xoá và task báo xong. Giờ commit nội bộ bỏ qua hook/ký; nếu vẫn
  lỗi, task báo FAILED và worktree được giữ nguyên.
- **`ateam goal` / `ateam run` chạy cùng lúc với TUI/web**: không còn đánh dấu FAILED các task giao diện đang chạy;
  mỗi task chỉ một tiến trình chiếm được (không chạy trùng).
- **Tự merge không phá merge dở của bạn** ở tab Git (trước đây gặp lỗi là `merge --abort`).
- **Huỷ task lúc đang chạy lệnh kiểm tra** giờ dừng hẳn, không giao agent "sửa lỗi test" nữa.
- Mục tiêu không còn kẹt ở "đang lập kế hoạch"/"đang review" khi trưởng nhóm gặp lỗi bất ngờ; lỗi của tác vụ nền
  được ghi vào log hệ thống thay vì im lặng.
- Bóc kế hoạch/review chắc hơn: bỏ qua `[]`/`{…}` rỗng hoặc không đúng mẫu agent in ra trước kết quả thật
  (vd `files: []`, nội dung package.json); không còn chậm theo bình phương với output nhiều dấu ngoặc.
- Runner: output chỉ có `\r` (spinner) hoặc một dòng cực dài không làm phình bộ nhớ/CPU; lệnh `!` chạy lâu
  (dev server) không còn rò bộ nhớ; agent để lại tiến trình chạy nền không làm task treo tới hết giờ; không rò fd
  khi không mở được pty.
- `ateam web` từ xa: người lạ đoán sai token nhiều lần không còn khoá luôn cả bạn (đã đăng nhập); `.GIT/…` (viết hoa)
  bị chặn như `.git/…` ở tab Code; tắt server thì dừng hẳn tiến trình con còn sống.
- TUI: tên nhánh git trên thanh trạng thái tự cập nhật ở mọi tab; bỏ ghi chú rác "your note" khi CLI in lại prompt.

## 0.19.1 — 17/10/2026

- **Sửa treo app khi xem diff có dòng cực dài** (vd `tsconfig.tsbuildinfo` một dòng ~500 nghìn ký tự mà `tsc` /
  `npm run build` ghi lại, file `*.min.js`): phần tô chữ khác nhau trong dòng (difflib, chạy theo bình phương) làm
  web và TUI đứng hàng giờ ở 100% CPU. Giờ dòng quá dài không so từng chữ, chỉ hiện 2.000 ký tự đầu (kèm số ký tự
  bị ẩn) như VS Code; web dựng diff trong thread riêng nên một diff nặng không làm treo cả server.

## 0.19.0 — 17/10/2026

- **🔍 Tìm & thay trong toàn dự án** như VS Code — web: ⌘⇧F hoặc mục 🔍 Tìm ở sidebar tab Code; TUI: **F3** hoặc
  `/search [từ khoá]`. Aa / nguyên từ / regex (`$1` trong chuỗi thay), lọc file gồm · bỏ qua, xem trước chữ cũ → mới,
  thay từng file hoặc tất cả. Tôn trọng `.gitignore`, bỏ file nhị phân, giữ CRLF/BOM/quyền file; file đang sửa dở
  chưa lưu không bị thay, file đang mở tự nạp lại.
- **📋 Popup Kế hoạch mới** (web + TUI `/plan`): đề bài → kế hoạch của trưởng nhóm (bảng các bước) → kết quả từng
  agent (markdown đầy đủ, prompt thu gọn) → tổng kết của trưởng nhóm (đầy đủ, có định dạng thay vì bị cắt 2 dòng).
- **Dán ảnh vào ô nhập web** (⌘V hoặc kéo-thả): ảnh lưu `.ateam/images/`, chèn `@ảnh` vào prompt như Ctrl+V của TUI —
  dùng được cả khi mở từ điện thoại / qua tunnel.

## 0.18.0 — 17/10/2026

- **⚡ Sửa nhanh vai trò · model · effort** (`/roles`, web: nút ⚡ ở tab Đội và mục Tuỳ chỉnh): mở thẳng bảng vai trò
  của `/setup` — chọn CLI (mọi CLI đã cài), model, effort cho từng vai trò rồi lưu là áp ngay, không phải đi lại
  cả 7 bước. Kiểu làm việc, quyền, worktree, lệnh kiểm tra, workflow mặc định giữ nguyên.

## 0.17.0 — 17/10/2026

- **📋 Xem lại kế hoạch của trưởng nhóm** sau khi đã duyệt / đã xong: nút 📋 trên thẻ mục tiêu (web) hoặc
  `/plan [mục tiêu]` (TUI và web). Task chia theo nguồn — kế hoạch ban đầu, theo workflow, bổ sung khi review,
  tiếp tục, giao việc chéo, thêm tay — kèm agent, thứ tự phụ thuộc, trạng thái và prompt.
- **✅ To-do theo dự án** (tab mới ở cả web và TUI, `/todo [việc]`): thêm, tick xong, sửa, đổi thứ tự, xoá việc đã
  xong. Lưu ở `~/.config/ateam/todos/` — ngoài thư mục dự án nên không cần `.gitignore`, không lẫn vào commit.
- **🎧 Nhạc lofi trên web**: nút ở thanh bên mở khung phát radio lofi online (Chillhop, Lofi Girl…) hoặc link YouTube /
  stream mp3 của bạn; chỉnh âm lượng, thu gọn để nghe nền, nhạc không ngắt khi đổi tab.
- Sửa popup Trợ giúp trên web: lệnh và mô tả thẳng cột, dòng mô tả nối tiếp không còn lạc sang cột lệnh.
- Sửa kiểu chữ markdown bị áp nhầm lên cả khung popup cỡ vừa (Trợ giúp, danh sách nhánh git) từ 0.14.0.

## 0.16.0 — 17/10/2026

- **Xem trước markdown ở tab Code (web)**: mở file `.md` có ba chế độ ở thanh trạng thái — *Sửa*, *Chia đôi*
  (preview cập nhật khi gõ, cuộn theo editor) và *Xem trước* (chỉ bản đã định dạng). `Ctrl/⌘+Shift+V` đổi chế độ,
  lựa chọn được nhớ cho lần sau.

## 0.15.0 — 17/10/2026

- **✨ Gợi ý workflow bằng AI**: ở form *Thêm workflow* (`/custom`, TUI lẫn web) gõ quy trình bạn muốn bằng lời
  thường, trưởng nhóm thiết kế sẵn các bước (agent trong đội, tiêu đề, prompt có `{goal}`, chạy sau bước nào,
  effort) và điền vào form để bạn sửa rồi lưu — không cần tự nghĩ từng bước. Tên được tự đặt không trùng
  workflow đã có; agent lạ thành trưởng nhóm, effort / thứ tự sai được bỏ.

## 0.14.0 — 17/10/2026

- **Giao diện web mới** kiểu terminal hiện đại (tối / giấy), cả trang đăng nhập khi dùng từ xa.
- **Markdown dễ đọc trên web**: log của agent, tab Nội dung / Kết quả và chi tiết kế hoạch hiện tiêu đề, danh sách,
  chữ đậm, `code`, khối ``` , bảng, link thay vì ký tự thô. Khối `<<<NOTE>>>` thành khung 📝 Ghi chú (kèm tên agent),
  `<<<DELEGATE>>>` thành khung ⇒ Giao việc, dòng `SUMMARY:` thành khung ✔ Tóm tắt. Tab Terminal giữ nguyên output.

## 0.13.1 — 17/10/2026

- **Âm thanh trên web**: mỗi loại thông báo một giai điệu ngắn (kế hoạch / diff chờ duyệt, agent hỏi, task lỗi /
  xung đột, mục tiêu xong) tổng hợp bằng Web Audio — không file, không dependency. Bật/tắt, âm lượng, nghe thử ở
  popup 🎨 Giao diện, lưu theo từng trình duyệt; nhiều thông báo cùng lúc chỉ phát một âm.
- Thông báo mới khi **mục tiêu kết thúc** (🏁 hoàn thành / chưa xong) — cả TUI lẫn web.

## 0.13.0 — 17/10/2026

- **Giữ phiên agent**: `/retry`, từ chối kèm góp ý, vòng sửa khi kiểm tra fail, trả lời câu hỏi của agent và
  `/continue` (thread `/task`) tiếp tục đúng phiên CLI (`claude --resume`, `codex exec resume`, `grok --resume`), chỉ
  gửi phần mới thay vì nhồi lại cả ngữ cảnh; `/continue m<id>` tiếp tục phiên lập kế hoạch của trưởng nhóm. Phiên
  không còn thì tự chạy lại với đủ ngữ cảnh. Token/cost của lượt resume đọc đúng file phiên. Cấu hình: `session_args`,
  `resume_args`, `session_re`.
- **Agent hỏi lại giữa task** bằng `<<<ASK>>>`: task chuyển sang *đang hỏi bạn*, câu hỏi hiện ở khung /grill (terminal
  và web) với phương án gợi ý; trả lời là agent làm tiếp trong cùng phiên, phần làm dở được giữ. Có thông báo.
  `ateam goal -y` / `ateam run` tự chọn phương án khuyên dùng.
- **Dùng từ điện thoại**: `ateam web --tunnel` (Cloudflare quick tunnel, https, không cần tài khoản), `--host 0.0.0.0`
  (LAN), `--public-url` (named tunnel / domain riêng). Chế độ từ xa bắt buộc token (`.ateam/web_token`), in URL + mã
  QR ra terminal và nút 📱 Điện thoại trên web; cookie HttpOnly, chặn Origin lạ, khoá khi sai token nhiều lần;
  `--readonly` chỉ xem, `--new-token` đổi token. Giao diện web gọn hơn ở màn hình ≤ 480px.

## 0.12.0 — 17/10/2026

- **Thông báo** khi có việc cần bạn: kế hoạch chờ duyệt, task chờ duyệt diff, task lỗi hoặc xung đột merge.
  Terminal: toast + chuông + thông báo macOS (Notification Center; Linux `notify-send`). Web: toast + thông báo của
  trình duyệt khi tab đang ẩn, tiêu đề tab hiện số việc chờ "(2) ateam". `/notify on|app|off|test`.
- **Tab 🧩 Tuỳ chỉnh** (terminal) / mục **Tuỳ chỉnh** ở sidebar (web): agent & workflow tuỳ chỉnh không còn chỉ là
  popup; `/custom` mở tab này.
- **Popup "Luồng mặc định"** (`/flow-setup`, nút ở tab Tuỳ chỉnh và ở bước *Kiểu làm việc* của `/setup`): chọn
  agent · model · effort cho từng bước của workflow chạy khi gõ mục tiêu, bật/tắt review cuối.
- **Dashboard** — tab 📊 Thống kê (terminal), mục Thống kê (web), `/dash`: token, cost, lượt, thời gian hôm nay /
  7 / 30 ngày, biểu đồ token 14 ngày, theo agent và theo model, lịch sử mục tiêu (task, agent, token, cost, kết quả;
  Enter / nút để `/continue`). Token của Claude Code và Codex đọc từ file phiên CLI tự ghi; agent khác ước tính.
  Cost theo bảng giá công khai, ghi đè bằng `[prices."<model>"]`. `/usage` dùng số thật này.
- Tab Git: commit xong thì xoá ô message (web trước đây giữ lại); chọn agent viết commit message (mặc định trưởng
  nhóm), lưu `commit_agent` dùng chung terminal và web.
- Web: JS/CSS có `?v=` theo phiên bản — nâng cấp xong không bị trình duyệt dùng file cũ trong cache.

## 0.11.2 — 16/10/2026

- Agent báo không nhận effort với model đang chọn (vd Antigravity + `claude-opus-4-6-thinking`: "--effort is not
  supported for model …") thì tự chạy lại ngay không kèm effort và ghi nhớ model đó, không còn lỗi task.

## 0.11.1 — 16/10/2026

- Sửa lỗi Antigravity `--model gemini-4-argon-medium conflicts with --effort=high`: model đã có effort trong tên
  thì không thêm cờ `--effort` nữa mà đổi sang biến thể đúng effort (vd `gemini-4-argon-high`) nếu `agy models` có.

## 0.11.0 — 16/10/2026

- **`ateam web` — giao diện web hiện đại, đủ chức năng như terminal** (http://127.0.0.1:8000, `--open`, `--port`):
  - Bảng Kanban, thẻ mục tiêu có tiến độ, duyệt kế hoạch bằng nút (đổi agent, sửa task), `/grill` bấm chọn, ngăn chi
    tiết task (log trực tiếp, diff, merge/từ chối, chạy lại, hỏi tiếp), tab Đội (bấm agent để đổi model/effort),
    Terminal (`!lệnh`, gợi ý script, link port).
  - Tab **Git**: stage/unstage/bỏ thay đổi, commit (trưởng nhóm viết message, amend, `--no-verify`), lịch sử, xem
    commit, revert, bỏ commit cuối, nhánh (tạo/chuyển/merge/đổi tên/xoá), stash, fetch/pull/push; phím như TUI.
  - Tab **Code**: cây thư mục + tìm file, nhiều file, editor CodeMirror 6 có phím vim (`:w :q :wq :e! :bn :bp`),
    tô cú pháp ~25 ngôn ngữ, giữ CRLF, hỏi khi file đổi trên đĩa, tự nạp lại khi agent sửa file đang mở.
  - Diff kiểu VS Code (2 cột / 1 cột, chữ đổi trong dòng, tô cú pháp, nhảy hunk, mở dòng đó ở tab Code) cho task và git.
  - `/setup` (wizard 7 bước), `/custom` (agent nhanh/nâng cao có xem trước lệnh, workflow), `/help`, `/usage`,
    `/models`, `/agents`, `/model`/`/effort` (bảng chọn), `/theme` (sáng/tối + màu nhấn dùng chung terminal), `/vim`,
    `/lang`, `/update` — mọi lệnh của TUI.
  - Ô nhập gợi ý cả tham số: `/task ` → agent → `:model` → `@effort`, task/mục tiêu/nhánh/workflow/file…; dòng giải
    thích `/continue`, F6 tiếp tục.
  - Một server cho mọi tab — không chạy trùng task. Cần `aiohttp` (extra `ateam[web]`).
- `ateam web --tui`: chính giao diện terminal trong trình duyệt (cần `textual-serve`).
- Mỗi dự án chỉ mở 1 phiên giao diện (terminal, `ateam web`, hoặc tab `--tui`) — phiên thứ hai báo đang mở ở
  phiên khác thay vì chạy bộ lập lịch thứ hai có thể chạy trùng task.
- Trang docs: mục mới giới thiệu `ateam web` kèm ảnh chụp thật (`scripts/site_shots.py --web`).
- Bên trong: logic wizard /setup, form /custom và báo cáo /usage, /agents… tách khỏi `tui.py` sang `wizard.py`,
  `reports.py` để TUI và web dùng chung.

## 0.10.0 — 16/10/2026

- **Tab 📝 Code — xem & sửa source ngay trong app, phím vim**: `/code @file[:dòng]` (hoặc `/edit @file`, phím
  `e` ở tab Git và màn hình diff). Tô màu cú pháp (pygments, không cần cài thêm), số dòng, nhiều file, lọc file
  ở cột trái. Phím vim cốt lõi: normal/insert/visual, `hjkl w b e 0 ^ $ gg G Ctrl+D/U`, số đếm, `x dd D dw cw cc yy
  p P J r u Ctrl+R`, `v V`, `/ ? n N *`, `:w :q :wq :q! :e! :<dòng> :bn :bp`. `/vim off` để sửa kiểu thường
  (Ctrl+S lưu).
- An toàn: agent sửa file đang mở → tự nạp lại nếu bạn chưa sửa, không thì báo (`:e!` / `:w!`); lưu khi file
  trên đĩa đã đổi thì hỏi trước khi ghi đè; ghi qua file tạm; giữ CRLF; file nhị phân không mở; thoát app khi
  còn file chưa lưu thì hỏi lại.
- Hiệu năng: chỉ vẽ dòng đang hiện, tô màu chạy nền sau khi ngừng gõ, file lớn tắt tô màu / chỉ đọc; vá hai chỗ
  của Textual tính lại toàn file mỗi khung hình / mỗi phím (file 60 000 dòng mở < 1 giây, gõ không giật).

## 0.9.0 — 16/10/2026

- **Đa ngôn ngữ — tiếng Việt / English** cho toàn bộ app: TUI, trợ giúp, thông báo, log hệ thống, wizard, tab
  Git, lệnh `ateam …`. Đổi bằng `/lang en|vi` (app tự mở lại), `ateam lang en|vi` (lưu lâu dài) hoặc
  `ateam --lang en …` (một lần) / biến `ATEAM_LANG`. Máy mới tự chọn theo `LANG`; người dùng cũ giữ tiếng Việt.
  Prompt gửi agent vẫn tiếng Anh như trước.
- **Theme màu**: `/theme` mở màn hình chọn 1 trong 21 theme dựng sẵn (tối/sáng: nord, dracula, gruvbox,
  tokyo-night, catppuccin, solarized…) cộng màu nhấn tuỳ chọn (xanh dương, tím, xanh lá, cam, hồng, vàng, xanh
  ngọc, đỏ), xem trước trực tiếp khi di chuyển, Esc trả theme cũ. Lệnh nhanh `/theme nord tím`. Màu trạng thái
  (đang chạy, xong, lỗi, chờ duyệt), viền popup, khung agent và diff đổi theo theme (diff dùng màu nền sáng trên
  theme sáng). Lựa chọn lưu ở `state.json`, dùng chung mọi dự án.
- **Thanh trạng thái** phía trên phím tắt: nhánh git ↑↓ và số file đổi, số task đang chạy / chờ / chờ duyệt /
  lỗi, tạm dừng, agent đang nghỉ vì hết hạn mức, theme và ngôn ngữ hiện tại (bấm để đổi).
- Tab Đội: viền khung agent theo trạng thái (đang chạy, đang nghỉ, lỗi gần nhất). Bảng việc: cột thời gian
  căn phải. Popup dùng viền màu chủ đạo của theme.

## 0.8.1 — 16/10/2026

- Khung hỏi đáp `/grill` dễ đọc hơn: phương án là chữ thường trên nền mặc định (trước đây nền cyan/xanh lá + chữ
  đen, khó đọc trên Terminal.app), số thứ tự có màu, phương án khuyên dùng in đậm kèm ★; dòng dài xuống hàng
  thụt lề thẳng chữ; dòng trống tách câu hỏi với phương án.

## 0.8.0 — 16/10/2026

- **`/grill <mục tiêu>` — trưởng nhóm "grill" bạn trước khi làm**: hỏi từng câu một (phạm vi, luồng, dữ liệu, ca
  biên, tiêu chí xong) kèm phương án gợi ý và phương án khuyên dùng, tự đọc code thay vì hỏi khi được. Trả lời ở
  ô nhập (gõ số / bấm để chọn phương án), "Để trưởng nhóm tự quyết", "Đủ rồi" để chốt. Xong thì trưởng nhóm viết
  bản đặc tả rồi lập kế hoạch; đặc tả đi kèm mục tiêu trong mọi prompt sau. Chạy được với mọi CLI.
- Tab 🌿 Git: ô **Bỏ qua hook (--no-verify)** dưới nút Commit và `/commit --no-verify <message>` (hoặc `-n`) để
  commit khi hook pre-commit/commit-msg (husky, lint-staged…) chặn. Commit bị hook chặn thì thông báo nhắc cách này.
- Tab Git: nút hàng stage gọn lại, không bị cắt ở terminal ~130 cột.

## 0.7.0 — 16/10/2026

- **Sửa: task của OpenCode lỗi "Unrecognized flag: --variant in command opencode run"** khi đặt effort. Bản
  OpenCode mới bỏ `--variant`; variant giờ ghi liền model (`--model xai/grok-4.7#medium`). Agent cũ và agent tuỳ
  chỉnh (vd `opencode-research`) tự được đổi khi đọc cấu hình. Cấu hình lên bản 8.
- **Tab 🌿 Git — quản lý git ngay trong app** (`/git`, Ctrl+T): nhánh, upstream, ↑ chưa push / ↓ chưa pull;
  file thay đổi theo nhóm (xung đột / đã stage / chưa stage) — Space stage/bỏ stage, `a` stage tất cả, `u` bỏ
  stage, Enter xem diff, `x` bỏ thay đổi (hỏi lại); commit, sửa commit trước (amend); **✨ trưởng nhóm viết commit
  message** từ diff theo kiểu các commit trước; lịch sử commit (xem diff, revert, bỏ commit cuối chưa push);
  nhánh (chuyển, tạo, đổi tên, merge, xoá, nhánh remote → nhánh local); fetch / pull / push (lần đầu tự tạo nhánh
  trên remote); stash (cất, lấy lại, áp dụng, xoá); huỷ merge dở. Lệnh tắt `/commit`, `/push`, `/pull`, `/fetch`,
  `/branch`, `/checkout`, `/stash`; `/git <lệnh>` chạy git bất kỳ ở tab Terminal. Không bao giờ hỏi mật khẩu
  trong app; đổi nhánh/pull/stash bị chặn khi agent đang chạy task.
- Cấu hình lên bản 8 (vì sửa OpenCode ở trên): file `~/.config/ateam/config.toml` cũ được sao lưu rồi thay
  bằng bản mới; model/effort đã chọn vẫn giữ.

## 0.6.1 — 16/10/2026

- **Sửa: Grok Build không sửa được file** (đã thử với grok thật): ở chế độ `-p`, `--permission-mode acceptEdits` của
  grok chặn cả việc sửa file ("permission required: Edit … headless run cannot ask for approval") mà task vẫn báo
  "xong". Giờ "chỉ sửa file" = `--permission-mode auto --deny Bash` (sửa/tạo file được, không chạy lệnh shell);
  Toàn quyền = `bypassPermissions`. Cấu hình cũ còn `acceptEdits` cũng được đổi khi chạy. Cấu hình lên bản 7.
- Grok bị chặn lệnh shell chỉ kể lại bằng lời (tiếng Anh/Việt) rồi thoát 0 — ateam nhận ra và báo task lỗi kèm
  hướng dẫn bật Toàn quyền.
- Grok Build có thêm mức effort `xhigh` (grok nhận: low, medium, high, xhigh); mức Tối đa ở wizard dùng `xhigh`.

## 0.6.0 — 16/10/2026

- **Tiếp tục mục tiêu hoặc thread đã xong**: chọn task rồi **F6** (Ctrl+O), bấm **↪ Tiếp tục** trong khung mục
  tiêu, hoặc `/continue` (gợi ý danh sách mục tiêu/thread đã kết thúc, dòng giải thích phía trên ô nhập).
  Mục tiêu được mở lại — trưởng nhóm lập task bổ sung dựa trên kết quả đã có; task giao tay thì cùng agent
  nhận các lượt trước kèm yêu cầu mới. Dòng lệnh: `ateam continue m12|t40 "yêu cầu"`. Báo khi mục tiêu xong.
- **Sửa: task của OpenCode (Grok) lỗi "File not found: You are …" khi mục tiêu/task nhắc `@file`**. `-f/--file`
  của `opencode run` là mảng nhận nhiều giá trị nên nuốt luôn prompt đứng sau thành tên file. Giờ ateam chèn
  `--` trước prompt khi cờ file đứng ngay trước nó.
- **Hỗ trợ Grok Build CLI** (`grok -p`, `-m`, `--reasoning-effort`, `--permission-mode`; model hỏi bằng `grok models`).
  Agent `grok` giờ chạy Grok Build; OpenCode thành agent riêng `opencode`. Cấu hình lên bản 6 (file cũ được sao
  lưu), lựa chọn đã lưu cho `grok` cũ (qua OpenCode) tự chuyển sang `opencode`.
- **Wizard thiết lập mới** (`/setup`, lần đầu mở app): hỏi từng bước — CLI đang dùng, kiểu làm việc, mức chi phí,
  CLI · model · effort cho từng vai trò (Trưởng nhóm, Code, Review, UI, Test, Nghiên cứu; một CLI hai model thì tự
  tạo thêm agent như `claude-review`), an toàn & duyệt code (quyền, worktree, duyệt diff), lệnh kiểm tra — rồi xem
  lại và lưu. Esc quay lại bước trước.
- **Nhanh hơn**: lướt bảng việc chỉ nạp log của dòng dừng lại và chỉ đọc phần cuối file log (log 5 MB: ~0,43 s →
  ~0,06 s mỗi dòng); đổi tab không còn hiệu ứng trượt và không vẽ tab đang ẩn (~0,4 s → ~0,1 s); mỗi lần làm mới
  chỉ đọc DB một lần, chỉ vẽ lại phần có thay đổi.
- **Sửa: log hiện mỗi chữ một dòng** khi terminal hẹp (cột log chỉ còn vài ký tự). Terminal dưới 110 cột thì bảng
  việc và log xếp dọc; đổi bề rộng cửa sổ thì log tự dàn lại.
- **Nút và popup gọn hơn**: nút chỉ có chữ `[ … ]` (màu chữ phân biệt, không nền), viền popup màu trung tính. Mọi
  popup có nút ✕; Esc chỉ đóng lớp trên cùng (đang mở danh sách chọn thì chỉ đóng danh sách); form đang sửa dở cần
  Esc hai lần.
- **Log bên phải**: prompt ateam bị CLI in lại được gập thành một dòng "‹prompt ateam gửi agent — đã ẩn›"; nút
  **🗑 Xoá log** phía trên ô log (chỉ ẩn trên màn hình, file log giữ nguyên; task chạy lại thì hiện log mới).

## 0.5.6 — 15/10/2026

- **Sửa: bật Toàn quyền cho agent ở /custom rồi quay lại /setup thì bị đè về "sửa file"**. Khi quay lại từ màn hình
  tuỳ chỉnh, form thiết lập khôi phục lựa chọn cũ của mọi ô (kể cả ô người dùng không đụng tới) và Ctrl+S ghi
  `full_access = false` vào `state.json`, đè lên `custom.toml`. Giờ chỉ giữ những ô đã đổi trong /setup; lưu
  agent ở /custom cũng bỏ các giá trị cũ của agent đó trong `state.json` (model, effort, vai trò, quyền).

## 0.5.5 — 15/10/2026

- **Quyền chạy lệnh cho agent**: cột *Quyền* mới ở `/setup` (cả agent có sẵn) và trong form agent — *sửa file*
  (mặc định) hoặc *toàn quyền* (chạy lệnh shell, mạng: lint, build, git push). ateam tự đổi cờ đúng từng CLI
  (claude `bypassPermissions`, codex `danger-full-access`, agy `--dangerously-skip-permissions`, opencode
  `--auto`); khoá cấu hình mới `full_access`.
- **Sửa: task bị tính "xong" dù agent bị từ chối quyền chạy lệnh** (agy in "a tool required the "command"
  permission … auto-denied" rồi thoát 0). Giờ task lỗi kèm hướng dẫn bật Toàn quyền.
- **Thêm agent đơn giản**: chọn nhà cung cấp (Claude Code, Codex, Antigravity, OpenCode), model, effort, quyền,
  vai trò — không còn phải điền lệnh và cờ CLI. Form đầy đủ vẫn ở nút *Nâng cao…* (cho Gemini, Aider, lệnh riêng).

## 0.5.4 — 15/10/2026

- **Chạy lệnh terminal trong app**: gõ `!yarn dev` (hoặc `/sh …`) — lệnh chạy trong thư mục dự án, output trực
  tiếp ở tab mới **💻 Terminal** (Ctrl+T xoay vòng ba tab): danh sách lệnh với trạng thái, thời gian, port phát
  hiện được (`:3000` + link), nút Dừng / Chạy lại / Xoá, nhiều lệnh song song. Gõ `!` để xem gợi ý: lệnh gần
  đây, script `package.json` (đúng pnpm/yarn/bun/npm theo lockfile), target `Makefile`. `/stop [số]`, `/term`.
  Thoát app dừng mọi lệnh đang chạy (không để lại dev server mồ côi).
- **`/update`** (và `ateam update`): kiểm tra phiên bản mới trên trang docs, có bản mới thì chạy lệnh cài một
  dòng (`get.sh`) ngay trong app, in tiến trình vào log hệ thống, xong nhắc thoát rồi mở lại. Bản cài từ mã
  nguồn (`pip install -e`) không bị ghi đè mà được chỉ dẫn `git pull`.
- **`/usage` hỏi hạn mức thật từ từng CLI** (song song, kết quả hiện khi xong): Claude Code `claude -p /usage`,
  Antigravity `agy -p /usage`, OpenCode `opencode stats --days 7`, Codex đọc `rate_limits` trong file phiên gần
  nhất. Khoá cấu hình mới `usage_command` theo agent; `ateam usage --local` chỉ in thống kê của ateam.

## 0.5.3 — 15/10/2026

- Cấu hình chung nâng lên bản 5: lần mở đầu tiên sau khi nâng cấp, `~/.config/ateam/config.toml` được sao lưu
  (`config.v4.….bak.toml`) và thay bằng file mặc định mới (effort codex mới); lựa chọn trong `state.json` và
  `custom.toml` giữ nguyên.
- **Sửa: danh sách model của Codex sai** (`gpt-5.5` báo lỗi *not supported when using Codex with a
  ChatGPT account*). ateam giờ hỏi danh sách thật bằng `codex debug models` (JSON, bỏ model ẩn) ở màn
  hình thiết lập / `/models codex làm mới`; danh mục dự phòng đổi sang `gpt-6.1-sol`, `gpt-6-astra`,
  `gpt-6-sol`, `gpt-6-luna`, `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-5.6-luna`; effort `low…max, ultra`
  (bỏ `minimal`). Model đang chọn không còn trong danh sách thì được nhắc chọn lại.
- **Log dễ đọc hơn** (cột log và ô agent ở tab Đội): tiêu đề mỗi lượt chạy tô màu; header và prompt mà
  Codex in lại được làm mờ/ẩn; lỗi JSON của CLI rút gọn thành `✗ Lỗi: …` (không lặp); `SUMMARY:`,
  `<<<NOTE>>>`, `<<<DELEGATE>>>` hiện thành *Tóm tắt*, *Ghi chú*, *Giao cho …*; `**đậm**`, `` `code` ``,
  gạch đầu dòng; log hệ thống tô theo biểu tượng ✓ ✗ ⚠. File log trên đĩa giữ nguyên.
- **`/task`**: gõ `/task ` hiện danh sách agent (model · effort · vai trò), gõ để lọc, Tab/Enter chọn.
  Prompt gửi agent giờ **đúng nguyên văn** bạn gõ, không còn bọc vai trò và luật DELEGATE/NOTE/SUMMARY.
- **Sửa: gõ tiếng Việt bằng OpenKey trong ô nhập bị mất chữ** ("xin chào" thành "xin cà", "việt" thành
  "iệt"). OpenKey gửi ký tự mồi U+202F trước khi xoá chữ cũ và tính nó vào số Backspace; Textual bỏ qua
  ký tự này nên Backspace thừa xoá mất một chữ thật. Ô nhập giờ ghi nhận ký tự mồi và nuốt đúng Backspace đi kèm.
  Thêm nữa, khi gõ nhanh bộ gõ bắn Backspace và chữ mới liền một lượt; Backspace trước đây đi vòng qua
  phím tắt của app nên chạy *sau* chữ mới và xoá luôn chữ vừa gõ ("tôi muốn" thành "to mun", lúc bị lúc
  không). Backspace/Delete giờ được ô nhập xử lý ngay, đúng thứ tự.
- **Thiết lập đội: sửa vai trò và chọn workflow mặc định** (`/setup`). Cột *Vai trò* giờ là ô nhập sửa được
  (lưu ở `state.json`, chỉ khi khác file cấu hình); hàng mới *⚙ Workflow mặc định*: chọn một workflow thì gõ
  mục tiêu là chạy theo workflow đó (ô nhập ghi rõ đang dùng workflow nào), không cần `/flow`. Lệnh mới
  `/goal <mục tiêu>` luôn để trưởng nhóm lập kế hoạch. `ateam goal` trên dòng lệnh không đổi.
- **Màn hình xem diff kiểu VS Code** (Ctrl+D, `/diff N`) thay cho việc in `git diff` thô vào cột log:
  danh sách file bên trái (trạng thái M/A/D/R, +/−), diff từng file bên phải có số dòng, tô màu cú pháp,
  nền xanh/đỏ cho dòng thêm/xoá và tô đậm đúng từ bị đổi. Mặc định hai cột (cũ | mới), `s` đổi một cột
  (terminal < 120 cột tự dùng một cột); `]` `[` nhảy giữa các đoạn đổi; `o` mở file trong VS Code bằng
  `code --diff`; Ctrl+Y merge ngay từ màn hình diff. Chế độ shared hiện cả file mới chưa track.
- **Kế hoạch dễ đọc và dễ duyệt hơn**: trong log, JSON kế hoạch / review của trưởng nhóm (kể cả khối
  ```` ```json ```` nhiều dòng) hiện thành danh sách *📋 Kế hoạch: N task* — mỗi task một dòng `#id agent@effort
  tiêu đề ⟵ sau #…` kèm đoạn đầu nội dung; review hiện *🔎 Review* + tóm tắt + việc giao thêm. Khung
  **Duyệt kế hoạch** có thêm ô chi tiết: ↑↓ chọn task nào thì thấy toàn bộ nội dung, agent, model · effort,
  phụ thuộc của task đó trước khi duyệt; mục tiêu hiện đủ (tới 300 ký tự).
- **Dọn bảng việc**: nút *🗑 Dọn N task đã xong* phía trên bảng (chỉ hiện khi có gì để dọn) và lệnh `/clear`
  xoá task xong/lỗi/huỷ/bị chặn của mục tiêu đã kết thúc (hoặc giao tay), mục tiêu đã kết thúc, cùng file log;
  task còn được task khác chờ thì giữ lại. Thống kê `/usage` không đổi.
- Trạng thái **đang chạy** (task, spinner, đồng hồ, thanh timeline, mục tiêu đang lập kế hoạch/review)
  đổi từ tím (magenta) sang **xanh dương**: Terminal.app vẽ magenta gần như đỏ, dễ nhầm với lỗi.

## 0.5.2 — 14/10/2026

- Cấu hình chung nâng lên bản 4: lần mở đầu tiên sau khi nâng cấp, `~/.config/ateam/config.toml` được
  sao lưu (`config.v3.….bak.toml`) và thay bằng file mặc định mới; lựa chọn trong `state.json` và
  `custom.toml` giữ nguyên.
- **Sửa: gõ tiếng Việt trong ô nhập bị lỗi font** (dấu rời khỏi chữ, sót dấu khi bộ gõ sửa chữ). Bộ gõ
  để bảng mã Unicode tổ hợp gửi chữ và dấu thành các ký tự riêng; terminal vẽ dấu lệch, còn Backspace của
  bộ gõ chỉ xoá một ký tự nên dấu cũ sót lại. Mọi ô nhập giờ gộp chữ về dạng dựng sẵn (NFC) và
  Backspace/Delete xoá trọn một chữ cùng dấu của nó.
- **Khung Duyệt kế hoạch**: khi trưởng nhóm (hoặc workflow, hoặc vòng review) có kế hoạch nháp, một khung
  viền vàng hiện ngay trên ô nhập ở cả tab Bảng việc và Đội, liệt kê từng task (agent, effort, tiêu đề,
  phụ thuộc) với nút *Duyệt & chạy*, *Sửa task*, *Đổi agent*, *Bỏ kế hoạch*. Kế hoạch mới tới thì con
  trỏ nhảy vào nút duyệt (Enter là chạy) nếu bạn không đang gõ dở; Esc quay về ô nhập.
- Ctrl+G duyệt kế hoạch đang hiện trong khung (trước đây duyệt mọi kế hoạch nháp cùng lúc).
- Phím thay thế **F2** (= Ctrl+G, duyệt & chạy) và **F5** (= Ctrl+R, chạy lại): terminal tích hợp của
  VS Code/Cursor trên macOS chặn Ctrl+G (Go to Line) và Ctrl+R (Run Recent Command). Footer và gợi ý
  giờ hiện F2/F5; phím Ctrl cũ vẫn dùng được.
- Lệnh mới `/drop [mục tiêu]`: bỏ kế hoạch nháp, huỷ mọi task nháp của nó.
- **Sửa: mọi task của Codex lỗi ngay** với `error: unexpected argument '--full-auto' found` — Codex 0.152
  đã bỏ cờ này. Lệnh mặc định đổi sang `codex exec --sandbox workspace-write` (cũng chạy trên bản Codex
  cũ). Cấu hình cũ còn `--full-auto` được tự đổi khi đọc; cấu hình chung nâng lên bản 4.
- `ateam doctor` so từng cờ trong `command` với `<lệnh> --help` (vd `codex exec --help`) và báo cờ
  CLI không còn nhận. Task lỗi vì CLI không nhận cờ thì thông báo lỗi nhắc chạy `ateam doctor`.
- **Sửa lỗi** `Lỗi: not enough values to unpack (expected at least 2, got 0)` khi gõ `/se` (hoặc `/set`)
  rồi Enter: danh sách gợi ý chèn `/set `, Enter lần nữa chạy `/set` không có tham số. Giờ gõ đủ tên một
  lệnh bắt buộc tham số rồi Enter chỉ chèn dấu cách chờ gõ tiếp; lệnh thiếu/sai tham số (`/set`, `/assign 3`,
  `/retry abc`, …) hiện cách dùng kèm gợi ý lệnh cùng tiền tố (`/set` → *hay ý bạn là /setup?*) thay vì lỗi.
- **`/compact [trọng tâm]`** (và `ateam compact`): trưởng nhóm tóm tắt ghi chú chung, mục tiêu gần đây và
  log hệ thống thành một ghi chú ngắn; prompt gửi agent về sau chỉ mang bản tóm tắt này cùng ghi chú mới
  hơn, thay vì cả chuỗi ghi chú cũ.
- **Tab Đội không còn bị trôi khi cuộn**: log của từng agent tự xuống dòng theo bề rộng ô (trước đây
  ô hẹp hơn 78 cột thì sinh thanh cuộn ngang, chữ bị cắt và vuốt trackpad làm log trôi ngang); màn hình,
  tab và lưới ô agent bị khoá không cuộn, chỉ log trong từng ô cuộn. Output agent được lọc thêm ký tự
  điều khiển C1 (U+0080–U+009F) và DEL, vốn có thể làm terminal xuống dòng/cuộn ngược và đẩy lệch TUI.

## 0.5.1 — 14/10/2026

- **Gõ `/` ở đầu ô nhập** hiện danh sách lệnh kèm tham số và mô tả, gõ tiếp để lọc; Tab chèn lệnh,
  Enter chạy luôn với lệnh không cần tham số. Gõ sai lệnh thì gợi ý lệnh gần nhất (`/stup` → `/setup`).
- **Trợ giúp trong bảng nổi** (`F1` hoặc `/help`): lệnh tô màu theo mục, đủ rộng để không bị gãy dòng
  như khi in vào cột log. Lần đầu mở app chỉ in phần *bắt đầu nhanh* thay vì toàn bộ trợ giúp.
- Bảng việc trống có hướng dẫn cách giao việc; mục tiêu chờ duyệt nhắc Ctrl+G; mục tiêu đang lập kế
  hoạch/review có spinner; cột trạng thái có biểu tượng (✓ ✗ ✎ ◆ …, spinner khi đang chạy).
- Thanh agent chỉ xuống dòng giữa các agent (không cắt đôi "(mặc định)"); terminal hẹp (< 140 cột) nới
  cột bảng việc để cột *Task* không bị đẩy mất; ô agent ở tab Đội gọn hơn (token ước tính xem ở `/usage`).
- Form workflow: tiêu đề cột thẳng hàng với ô nhập, ô chọn agent không còn bị gãy thành 2 dòng.

## 0.5.0 — 14/10/2026

- Thêm **agent và workflow tuỳ chỉnh**: `/custom` (hoặc nút *Agent & workflow tuỳ chỉnh…* ở màn hình
  thiết lập) mở màn hình quản lý cùng kiểu màn hình thiết lập. Form thêm agent có mẫu (claude, codex,
  agy, opencode, Gemini CLI, Aider, trống), các ô lệnh/vai trò/model/effort/cú pháp `@file`/dự phòng và
  dòng xem trước lệnh thật. Agent mới vào đội ngay, không cần mở lại app.
- Workflow = chuỗi bước dựng sẵn (agent, tiêu đề, prompt có `{goal}`, chạy sau bước nào, effort riêng),
  chạy bằng `/flow <tên> <mục tiêu>` hoặc `ateam flow <tên> <mục tiêu>` mà không cần trưởng nhóm lập kế
  hoạch; có mẫu tính năng mới, sửa lỗi, review code. `ateam flows` / `/flow` liệt kê.
- Lưu ở `~/.config/ateam/custom.toml` (khoá `[agents.*]`, `[workflows.*]` dùng được cả trong file cấu
  hình); file này không bị thay khi `config.toml` nâng cấp. DB thêm cột `goals.workflow`.

- Thêm màn hình **Thiết lập đội AI** khi mở app lần đầu (mở lại: `/setup` hoặc `ateam setup`): chọn
  agent nào tham gia, trưởng nhóm, model và effort từng agent trong một màn hình; Ctrl+S lưu, Esc bỏ
  qua. Trước khi hiện form, ateam hỏi **song song** các CLI có lệnh liệt kê model (`opencode models`,
  `agy models`, tối đa 20 giây) để bảng chọn có sẵn model thật; lỗi hoặc hết giờ thì dùng danh mục có sẵn.
- Lựa chọn lưu ở `state.json` (`agents.<tên>.enabled`, `lead`, `onboarded`); chỉ ghi giá trị khác file
  cấu hình, nên sửa file vẫn có tác dụng.
- `ateam models --refresh` và lần hỏi model khi mở app giờ chạy song song.
- **Dán ảnh** vào ô nhập bằng **Ctrl+V** (macOS: `osascript`/`pngpaste`; Linux: `wl-paste`/`xclip`):
  ảnh lưu ở `.ateam/images/` và được chèn dạng `@ảnh`; kéo-thả file ảnh vào terminal cũng thành `@ảnh`.
  Mỗi agent nhận ảnh theo CLI của nó: Codex thêm cờ `--image=…`, OpenCode `-f`, Claude/agy `@ảnh`.
  Khoá mới `image_args` theo agent. Ảnh trong `.ateam/` (không có ở worktree) được truyền bằng đường dẫn tuyệt đối.

## 0.4.0 — 14/10/2026

- Gõ `@` trong ô nhập để chọn file/thư mục của dự án (lọc khi gõ, ↑↓ chọn, Tab/Enter chèn, Esc đóng).
  Khi chạy, `@đường/dẫn` được đổi sang cú pháp của từng agent: `@path` cho Claude Code và agy, đường
  dẫn thường cho Codex, đường dẫn + `-f path` cho OpenCode. Khoá mới `file_ref`/`file_args` theo agent
  để tự chỉnh; `ateam doctor` và `/agents` in cú pháp đang dùng.
- Thêm: xem model và effort mỗi agent hỗ trợ. Tab Đội hiện danh sách ngay trong ô từng agent (mục đang
  dùng tô đậm); `/model <agent>` và `/effort <agent>` (không kèm giá trị) hoặc bấm vào tiêu đề ô agent
  mở bảng chọn; lựa chọn được lưu và đi thẳng vào cờ CLI như `/model <agent> <tên>`.
- Thêm `/models [agent]`, `ateam models [agent] [--refresh]`. Danh mục model/effort có sẵn cho
  claude, codex, agy, opencode; với `opencode models` / `agy models`, ateam hỏi CLI danh sách thật
  (lần đầu mở app, hoặc `/models <agent> làm mới`) và lưu vào `state.json`.
- Khoá cấu hình mới (không bắt buộc): `models`, `models_command`, `models_filter`.
- Trang docs: thêm khối `previews` vào `wrangler.jsonc` để Workers Builds dựng được bản xem trước cho
  nhánh PR.

## 0.3.1 — 14/10/2026

- Sửa: phím tắt Ctrl+D, Ctrl+K… không có tác dụng khi con trỏ đang ở ô nhập (mặc định khi mở app) —
  ô nhập của Textual nuốt phím. Các phím tắt của app giờ có `priority=True`.
- Sửa: `ateam merge` (dòng lệnh) thất bại trên máy chưa cấu hình git identity vì không chạy bước
  setup; identity dự phòng `ateam <ateam@localhost>` giờ được kiểm tra ngay trước mỗi commit/merge.
- Thêm bộ test tự động (19 test, agent giả lập trong `tests/fakebin`) và CI GitHub Actions
  (Ubuntu + macOS, Python 3.9 và 3.13).
- Thêm tài liệu cho người phát triển và AI agent: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `docs/`.
- Bỏ hàm thừa `runner.build_argv`.

## 0.3.0 — 14/10/2026

- Tự kiểm tra sau mỗi task: `[verify]`, `/verify <lệnh>`; test fail thì giao sửa kèm log (tối đa
  `max_fix_attempts`), bỏ qua khi task không đổi file.
- Chế độ worktree `merge = "review"`: task dừng ở "chờ duyệt"; `/diff` (Ctrl+D), `/merge` (Ctrl+Y),
  `/reject <task> [góp ý]`; CLI `ateam diff|merge|reject`.
- Hạn mức: nhận diện thông báo rate limit/usage limit, tạm nghỉ đến giờ hồi, chuyển task sang
  `fallback`, trưởng nhóm dự phòng `lead_fallback`; `/usage`, `/cooldown`, `ateam usage|cooldown`.
- Bảng `runs` thống kê lượt chạy; cột task `base`, `head`, `attempts`.
- Cấu hình lên `config_version = 3` (file cũ được sao lưu và thay).
- Trang docs + gói tải trên Cloudflare Workers; cài một lệnh qua `scripts/get.sh`.

## 0.2.0 — 14/10/2026

- Tab "Đội" (Ctrl+T): ô log trực tiếp cho từng agent, task đang chạy, thời gian, cảnh báo im lặng,
  timeline Gantt.
- Model và effort theo agent (`/model`, `/effort`, `ateam set`, lưu ở `state.json`) và theo task
  (`/task agent:model@effort`, `/set`); trưởng nhóm tự chọn effort (`lead_sets_effort`).
- Cấu hình `config_version = 2` với `model_args`/`effort_args`/`efforts`; agy chạy với
  `--mode accept-edits --print-timeout 0`; grok dùng `opencode run` + `model`.

## 0.1.0 — 14/10/2026

- Bản đầu: TUI Textual, bảng việc SQLite, trưởng nhóm lập kế hoạch/review, phụ thuộc, giao việc chéo
  (`<<<DELEGATE>>>`), ghi chú (`<<<NOTE>>>`), chế độ shared/worktree, CLI headless, `install.sh`.
