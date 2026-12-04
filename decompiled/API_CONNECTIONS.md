# Các kết nối API / mạng trong ứng dụng DVC (từ mã decompile)

Nguồn: `hotroDVC_main.py`, `edvc_gui.py`, `edvc_requests.py`, `edvc_intake.py`.
Số dòng tham chiếu theo các file đã decompile trong thư mục này. Khóa/mật khẩu không được chép vào đây.

## 1. Cổng DVC của Kho bạc (Oracle ADF) – dịch vụ chính

| Host | Vai trò | Nơi dùng |
|---|---|---|
| `https://dvc.vst.gov.vn` | Cổng DVC chính (nguồn mặc định) | `edvc_gui.py:38-42`, `edvc_requests.py:43`, `edvc_intake.py` |
| `https://tracuudvc.vst.gov.vn` | Cổng tra cứu DVC (nguồn thứ 2, chọn trong GUI) | `edvc_gui.py:39` |

Kiểu kết nối: HTTP bằng `requests.Session`, `verify=False` (**tắt kiểm tra SSL**, `edvc_requests.py:42`), parse HTML/XML ADF (`javax.faces.ViewState`, `_adf.ctrl-state`, `_afrLoop`, `X-ORACLE-DMS-ECID`).

Các endpoint (đều dưới `/backend/faces/`):

| Method | Đường dẫn | Mục đích | Vị trí |
|---|---|---|---|
| GET | `/backend/faces/login` | Lấy trang đăng nhập, ctrl-state, ViewState | `edvc_requests.py:189`, `edvc_intake.py:214`, `hotroDVC_main.py:259` |
| POST | `/backend/faces/Home?_adf.ctrl-state=…` | Đăng nhập. Form gồm `r1:0:pt1:sf1:it1` (user), `r1:0:pt1:sf1:it2` (mật khẩu), event `cbLogin` | `edvc_requests.py:220`, `edvc_intake.py:237`, `hotroDVC_main.py:283` |
| GET/POST | `/backend/faces/YCTTTimKiemDonGian` | Tìm kiếm hồ sơ (lọc theo ngày KBNN hoàn thành), phân trang | `edvc_requests.py:46,308,360,383` |
| GET | `/backend/faces/adf.dialog-request?…` | Mở chi tiết hồ sơ và hộp thoại In chứng từ, lấy HTML iframe | `edvc_requests.py:616,781` |
| GET/POST | `/backend/faces/GNHSTiepNhanHoSo` | Màn hình tiếp nhận hồ sơ: kiểm tra, in chứng từ UNC/GRDT | `edvc_intake.py:17,182,391,455,556` |

Dữ liệu trả về được parse (`edvc_parser.py`) rồi lưu vào SQLite cục bộ `edvc_local.db`.
Tài khoản đăng nhập cũng được lưu trong DB này (`edvc_db.EDVCDb.save_login_credentials`).

## 2. Báo cáo TABMIS (Oracle BI Publisher)

| Host | Báo cáo | Vị trí |
|---|---|---|
| `https://tkptnv.vst.gov.vn/xmlpserver/BAOCAO_TABMIS/PUBLISHER/REPORT/P_BAOCAOSODU_12_COA_FINAL.xdo?...` | Báo cáo số dư (tham số cấp NS, ctmt, QHNS, ngày hiệu lực…) | `hotroDVC_main.py:5296,5320` |
| `https://tkptnv.vst.gov.vn/xmlpserver/BAOCAO_TABMIS/PUBLISHER/REPORT/P_R_B503_1.xdo?...` | Báo cáo B5-03 (tham số chương…) | `hotroDVC_main.py:5594,5626` |

Mở bằng Selenium (`driver.get`) trong tab mới của Chrome đã đăng nhập (trang có ô `idUser`).

## 3. Google Sheets (gspread + service account)

| Host | Mục đích | Vị trí |
|---|---|---|
| `https://spreadsheets.google.com/feeds`, `https://www.googleapis.com/auth/drive` (scope) | Phạm vi OAuth | `hotroDVC_main.py:1244-1245,1276` |
| `https://oauth2.googleapis.com/token`, `accounts.google.com/o/oauth2/auth`, `www.googleapis.com/oauth2/v1/certs`, `www.googleapis.com/robot/v1/metadata/x509/gsheet%40loyal-conduit-429606-k1.iam.gserviceaccount.com` | Xác thực service account (khóa nhúng trong code, đã che trong repo) | `hotroDVC_main.py:1246,1278` |

- Spreadsheet ID: `19AM_AEJEluUprFU8FNGfxpHBLXaG6xOs0OF0I2xw6kk`
- `get_google_sheet_data()` đọc `Sheet1`, `get_google_sheet_data2()` đọc `Sheet2` (`open_by_key(...).worksheet(...).get_all_values()`).
- Được gọi rất nhiều nơi (dòng 223, 661, 1307, 3119…) và có vẻ dùng làm danh sách tài khoản/cấu hình/cấp phép (`get_credentials`, `get_machine_activation_key` lấy số serial BIOS qua `wmic`).

## 4. Tải ChromeDriver

| URL | Mục đích | Vị trí |
|---|---|---|
| `https://googlechromelabs.github.io/chrome-for-testing/LATEST_RELEASE_{release_key}` | Tra phiên bản driver khớp với Chrome | `hotroDVC_main.py:839` |
| `https://storage.googleapis.com/chrome-for-testing-public/{ver}/win64/chromedriver-win64.zip` | Tải và giải nén `chromedriver.exe` | `hotroDVC_main.py:824,851-855` |

Có hỗ trợ proxy hệ thống (đọc registry `Internet Settings`, dòng ~797).

## 5. Khác

| URL | Mục đích | Vị trí |
|---|---|---|
| `https://zalo.me/0947043474` | Mở chat Zalo hỗ trợ | `hotroDVC_main.py:6263` |
| `https://www.google.com/search?q={label_content}` | Mở tìm kiếm Google | `hotroDVC_main.py:6265` |
| `devforum.info/DEMO/phaohoa/*`, `fonts.googleapis.com`, `s3-us-west-2.amazonaws.com/s.cdpn.io/...`, `lh3.googleusercontent.com/...`, `tinhdaudathaolienvn.com/...` | Tài nguyên giao diện (hiệu ứng pháo hoa, ảnh Noel nhúng trong HTML) | `hotroDVC_main.py:6085-6092` |
| `convertapi` | Chỉ có `import convertapi` (dòng 50), chưa thấy nơi gọi trong phần decompile được; có thể nằm trong hàm lỗi `convert_pdf` | xem `disassembly/main.dis.txt` |

## Lưu ý

- Các hàm decompile lỗi (`convert_pdf`, `_check_c202a_quytrinh`, `tim_de_quy`…) có thể còn gọi API chưa liệt kê; `edvc_db.py` chỉ là SQLite cục bộ.
- Các điểm rủi ro: `verify=False` (SSL), service account nhúng trong mã, mật khẩu DVC lưu trong SQLite cục bộ.
