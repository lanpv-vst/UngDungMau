# Demo quản lý bán hàng – yến, rượu, quán cà phê

Web app Google Apps Script chạy trên điện thoại, dữ liệu nằm trong một file Google Sheet.

## Chức năng

| Màn hình | Làm được gì |
| --- | --- |
| **Bàn** | Sơ đồ 12 bàn (trong nhà, sân vườn); bàn có khách hiện tạm tính và thời gian ngồi. Gọi món, sửa món, ghi chú món (ít đá…), chuyển bàn, in phiếu tạm tính, hủy đơn, thanh toán |
| **Bán lẻ** | Bán yến khô, yến hủ, rượu, mang về; nhập tên và số điện thoại khách (tự nhận khách quen); chặn bán quá tồn |
| **Thanh toán** | Giảm giá (số tiền hoặc 5%, 10%), tiền mặt có tính tiền trả lại, chuyển khoản có mã VietQR kèm số tiền (khi đã nhập tài khoản), in hóa đơn khổ 80 mm |
| **Đơn hàng** | Xem theo ngày, lọc tại bàn / bán lẻ / đang phục vụ / đã hủy, tìm theo mã đơn, tên khách, SĐT, món |
| **Hàng hóa** | Tồn kho, giá trị hàng tồn, cảnh báo sắp hết, thêm/sửa mặt hàng, kiểm kê (nhập tồn thực tế), nhập hàng (có cập nhật giá vốn) |
| **Báo cáo** | Hôm nay / 7 ngày / 30 ngày / tháng này / tháng trước: doanh thu, lãi gộp, số đơn, biểu đồ theo giờ/ngày, theo nhóm hàng, tiền mặt / chuyển khoản, hàng bán chạy, khách mua nhiều |

Đồ uống pha chế không quản lý tồn; yến và rượu quản lý tồn (cột `QuanLyTon`).

## Dữ liệu (file Google Sheet)

| Tab | Cột |
| --- | --- |
| SanPham | MaSP, TenHang, NhomHang, DVT, GiaVon, GiaBan, TonDau, TonToiThieu, QuanLyTon, DangBan, GhiChu |
| Ban | MaBan, TenBan, KhuVuc |
| DonHang | MaDon, NgayGio, LoaiDon, MaBan, KhachHang, SDT, TrangThai, TamTinh, GiamGia, TongTien, KhachDua, HinhThucTT, GhiChu, NguoiBan, GioThanhToan |
| ChiTietDon | MaDong, MaDon, MaSP, TenHang, SoLuong, DonGia, GiaVon, ThanhTien, GhiChu |
| NhapHang | MaNhap, NgayGio, MaSP, SoLuong, DonGia, NhaCungCap, GhiChu |
| CaiDat | Khoa, GiaTri, MoTa |

Tồn = TonDau + nhập − bán (đơn chưa hủy). Lần đầu chạy, app tự tạo file "Dữ liệu bán hàng - Demo" kèm số liệu mẫu 30 ngày
(khoảng 700 đơn). Menu ☰ → *Tạo lại dữ liệu mẫu* để làm mới trước khi đưa khách xem.

## Triển khai

1. Tạo project Apps Script, chép `Code.gs`, `Index.html`, `appsscript.json`.
2. Chạy hàm `caiDat` một lần trong trình soạn thảo, cấp quyền (tài khoản Gmail cá nhân: *Nâng cao → Đi tới … (không an toàn)*).
3. Triển khai → Ứng dụng web. Bản demo đặt *Thực thi với tư cách: Tôi*, *Ai có quyền truy cập: Bất kỳ ai* để khách mở link là
   dùng được, không cần đăng nhập. **Ai có link đều sửa được dữ liệu demo** – khi bán thật cần đổi sang đăng nhập Google và phân quyền.

## Kiểm tra

```bash
TZ=Asia/Ho_Chi_Minh node test-mock.cjs
```

## Bản đang chạy

- Project Apps Script: `1YBJJk_3wOXM7u-IFqBlV19dSrMXn6oWvl_JuZBO9Hi_2GhtnKtSetirL`
- Deployment (giữ link khi cập nhật: tạo version mới rồi update deployment này):
  `AKfycbwmW-Fwk0vR7SX8Ng4VS5oBmjwyYTZGpFNETUOSnVXJZ_yF6JnkBUH8AdHcLSyOvf2YHQ`
