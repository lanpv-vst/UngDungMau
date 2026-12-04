# DVC → Google Sheet (chạy trên máy)

Cổng `dvc.vst.gov.vn` chỉ vào được từ mạng nội bộ/VPN, nên Apps Script không gọi trực tiếp được.
Script này chạy trên máy của bạn, lấy danh sách hồ sơ rồi đẩy lên Google Sheet qua web app Apps Script.

## Cài đặt
1. Python 3.9+ và `pip install -r requirements.txt`
2. Sao chép `config.example.json` thành `config.json`, điền `username`, `webapp_url` (link `/exec`), `token`
   (cùng giá trị `TOKEN` trong `../appscript-dvc/Code.gs` trên Apps Script). **Không commit `config.json`.**

## Chạy
```bash
python dvc_to_sheet.py --dry-run   # thử: chỉ in danh sách
python dvc_to_sheet.py             # lấy danh sách và ghi lên Sheet
```
Mật khẩu được hỏi khi chạy (hoặc biến môi trường `DVC_PASSWORD`), không lưu vào file.

Hẹn giờ trên Windows: Task Scheduler chạy `python dvc_to_sheet.py` (cần đặt `DVC_PASSWORD` cho tác vụ).

## Kết quả
Sheet "DVC - Hồ sơ chờ tiếp nhận" (tự tạo lần đầu trong Drive của chủ script) có 2 tab:
`ChoTiepNhan` (trạng thái chứa "chờ tiếp nhận") và `TatCa`.

Lưu ý: logic đăng nhập/lấy danh sách được dựng lại từ mã decompile, chưa thử với cổng thật.
