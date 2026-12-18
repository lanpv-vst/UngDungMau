# Tiện ích Chrome "Hỗ trợ DVC"

Chuyển hotroDVC (exe) thành tiện ích trình duyệt (Manifest V3), làm theo giai đoạn.

| Giai đoạn | Nội dung | Trạng thái |
|---|---|---|
| 1 | Khung tiện ích, danh sách hồ sơ Tiếp nhận, thống kê theo trạng thái, cảnh báo quá hạn (giờ làm việc, trừ T7/CN), tự tiếp nhận hồ sơ gấp (tắt mặc định), ghi Google Sheet, cấp phép bằng mã máy | Xong, chưa thử với DVC thật |
| 2 | iDVC: lọc theo ngày KBNN hoàn thành, đọc giấy rút dự toán + ủy nhiệm chi, kiểm tra trùng/hợp đồng/MLNS | Xong, chưa thử với DVC thật (kiểm tra danh mục MLNS/chương chưa nối) |
| 3 | Mở chi tiết hồ sơ, in chứng từ, duyệt/tiếp nhận hàng loạt (inhoso, xulyhs) | Chưa làm |
| 4 | Đọc Excel (SheetJS), báo cáo TABMIS, các hàm decompile lỗi (convert_pdf, check C202a...) | Chưa làm |

Kiểm thử: `NODE_PATH=<nơi có jsdom> node tests/test_adf.js && node tests/test_flow.js && node tests/test_parser.js && node tests/test_kiemtra.js && node tests/test_idvc.js`

Khác bản exe: không lưu mật khẩu DVC (dùng phiên đăng nhập của trình duyệt), không nhúng khóa service account,
cấp phép bằng "mã máy" + Google Sheet của tác giả thay cho serial BIOS + file Excel trên ổ mạng.
