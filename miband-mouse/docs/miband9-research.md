# Nghiên cứu Xiaomi Smart Band 9: app ngoài làm được gì, cảm biến lấy từ đâu

Cập nhật: 16/12/2026. Thiết bị thử: Xiaomi Smart Band 9 (M2345B1), firmware 2.3.98 Global, kết nối qua Notify for Xiaomi.

Ký hiệu: ✅ đã thử trên Band thật và chạy · ❌ đã thử trên Band thật và không chạy · 📄 chỉ theo tài liệu hoặc mã nguồn người khác, chưa thử · ❓ chưa rõ

## 1. Hai "tầng" có thể can thiệp

| Tầng | Là gì | Ai dùng | Quyền |
|---|---|---|---|
| **A. App trên Band** (quick app Vela, file `.rpk`) | Chạy trên chính Band, viết bằng JS/`.ux` | BandMouse, MiBandBox, Notify Maps | Hẹp: chỉ các module `@system.*` mà firmware mở |
| **B. App đồng hành trên điện thoại** | Nói chuyện với firmware qua Bluetooth bằng giao thức protobuf của Xiaomi | Mi Fitness, Notify, Gadgetbridge, AstroBox | Rộng: đồng bộ sức khỏe, thông báo, nhạc, cài rpk, mở bài tập… |

Band chỉ cho **một** app đồng hành kết nối tại một thời điểm (Mi Fitness *hoặc* Notify *hoặc* Gadgetbridge).

## 2. Tầng A: module cho app trên Band

Danh sách theo [tài liệu Vela](https://iot.mi.com/vela/quickapp/zh/features/). Cột "Band 9" ghi kết quả đã thử hoặc bảng hỗ trợ trong tài liệu.

| Module | Dùng để | Band 9 |
|---|---|---|
| `system.router`, `app`, `device`, `configuration` | Trang, thông tin máy | ✅ |
| `system.interconnect` | Nhắn tin Band ↔ app điện thoại (qua Notify/Mi Fitness) | ✅ (BandMouse đang dùng) |
| `system.storage`, `system.file` | Lưu dữ liệu, đọc ghi file `internal://` | ✅ storage · 📄 file |
| `system.vibrator`, `brightness`, `prompt` | Rung, giữ sáng màn hình, toast | ✅ |
| `system.sensor` (gia tốc, la bàn, áp suất, tim, ánh sáng, bước…) | Cảm biến | ❌ **mọi hàm đăng ký đều n=0**, không lỗi (SensorProbe 1.1) |
| `@service.health` (không có trong tài liệu) | Nhịp tim (`get_hr`), số liệu trong ngày, `subscribeSamples` | 📄 [lvdong](https://github.com/CarryPOi/lvdong) đọc được `get_hr()` |
| `service.sensor/motion/sport/gesture`, `system.health/motion/sport/gesture` | — | ❌ không tồn tại (NULL) |
| `system.fetch` (mạng) | HTTP | 📄 tài liệu ghi **không hỗ trợ** Band 9 |
| `system.bluetooth.ble` | Quét BLE | 📄 tài liệu ghi **không hỗ trợ** Band 9 |
| `system.audio`, `record`, `geolocation` | Âm thanh, ghi âm, GPS | ❓ Band 9 không có loa/micro/GPS |
| `system.event` | Sự kiện hệ thống | ❓ tài liệu ghi không hỗ trợ Band 9 |

Ghi chú kỹ thuật:
- `@system.sensor` chỉ có **một ô đăng ký chung cho cả app**. Hủy đăng ký diễn ra trễ, nên đăng ký lại ngay sau khi hủy sẽ bị hủy theo (theo [MiBandBox](https://github.com/lkjhg10576/MiBandBox) AGENTS.md). BandMouse 1.7 đã làm đúng cách này mà vẫn n=0. Vậy là firmware 2.3.98 chặn, không phải lỗi code.
- Module không khai báo trong `manifest.json` thì công cụ build từ chối. Gọi qua `globalThis['$app_require$']('@app-module/…')` thì bỏ qua được bước kiểm tra này (SensorProbe dùng cách đó).
- Gọi hàm ẩn của `@service.health` như `nativeInst` có báo cáo làm Band khởi động lại (lvdong). Không gọi hàm lạ.

**Kết luận tầng A:** app trên Band là giao diện tốt (chạm, vuốt, rung, hiển thị, nhắn tin với điện thoại), nhưng **không lấy được chuyển động**.

## 3. Tầng B: Band gửi gì cho app đồng hành (giao thức protobuf)

Nguồn: mã nguồn Gadgetbridge, thư mục `GBProtobufGenerator/src/main/proto/xiaomi/` và `service/devices/xiaomi/` (bản ngày 14/12/2026).

Nhóm lệnh: tài khoản, hệ thống, mặt đồng hồ, **sức khỏe (type 8)**, lịch, nhạc, thông báo, thời tiết, lịch trình, **rpk (cài app, nhắn tin với app)**, danh bạ, tải dữ liệu.

### 🔑 Phát hiện quan trọng: luồng gia tốc + con quay thô ~100 Hz

Trong nhóm sức khỏe có lệnh **8/53 `RawSensorBatch`**:

```proto
message AxisSensor { optional uint64 timestamp = 1; optional float x = 2; optional float y = 3; optional float z = 4; } // m/s²
message RawSensorBatch { repeated AxisSensor accel = 5; repeated AxisSensor gyro = 6; }
```

- Mỗi gói có **10 mẫu gia tốc + 10 mẫu con quay**, khoảng 100 Hz, tức cứ ~0,1 giây một gói. Đủ nhanh để nhận "hất cổ tay".
- **Cách bật** (`XiaomiSleepAsAndroidManager.java`): điện thoại ra lệnh mở một **bài tập ẩn** loại `sport = 810` (AstroBox đặt tên là `MOTION_SENSING_GAME`, tức "trò chơi cảm ứng chuyển động"):
  1. Gửi `WORKOUT_WATCH_STATUS (8/26)` với `status = FINISHED` để đóng bài tập cũ.
  2. Chờ 500 ms, rồi gửi `WORKOUT_WATCH_STATUS (8/26)` với `status = STARTED`, `sport = 810`, `supportedVersions = 3`, kèm giờ và múi giờ.
  3. Band gửi `WORKOUT_WATCH_OPEN (8/30)`, điện thoại trả lời `WorkoutOpenReply`.
  4. Band bắt đầu đẩy `8/53 RawSensorBatch` liên tục.
  5. Phải gửi lại STARTED mỗi ~24 giây, và đẩy số liệu bài tập (`8/49`) mỗi 1–5 giây. Nếu không, Band tự đóng bài tập hoặc tắt màn hình bài tập.
  6. Dừng: gửi PAUSED rồi FINISHED, cách nhau ≥ 500 ms.
- ✅ **Đã xác nhận trên Band 9 (firmware 2.3.98) ngày 16/12/2026:** file `sensors.csv` xuất từ Notify (tích hợp Sleep as Android) có 5995 mẫu gia tốc trong 66,5 giây, tức **~90 mẫu/giây**, mỗi mẫu cách nhau ~10 ms. Đơn vị m/s² (khi để yên độ lớn ≈ 9,8). Cử động tay mạnh lên tới ~30 m/s². Cứ 9 mẫu lại có một dòng `0;0;0;0` (ranh giới gói). Định dạng mỗi dòng: `thời_gian_µs;x;y;z`. File không có cột con quay.
- Gadgetbridge dùng luồng này cho **Sleep as Android** (theo dõi giấc ngủ bằng gia tốc), từ khoảng tháng 8–10/2026. Mặc định bật cho **mọi** Band protobuf, gồm cả Band 9 (`MiBand9Coordinator` không tắt). Chú thích trong code nói số thứ tự trường được đo trên **Band 10**, nhưng kết quả `sensors.csv` ở trên cho thấy Band 9 cũng gửi.
- Trong lúc chạy, Band hiện màn hình bài tập. Pin tốn hơn bình thường vì Bluetooth gửi liên tục.

Đây là **con đường duy nhất tìm được** để lấy cả gia tốc lẫn **con quay** từ Band 9, kiểu WearMouse.

### Điều kiện để dùng

- Lệnh trên phải gửi từ **app đồng hành đã xác thực** với Band. Hiện đó là Notify. App BandMouse **không** tự gửi được khi Notify đang giữ kết nối.
- Ba hướng:
  1. **Thử nhanh, không cần code:** dùng Gadgetbridge (bản nightly) làm app đồng hành, rồi bật Sleep as Android (có bản dùng thử) và xem có đồ thị gia tốc không. Gadgetbridge cần **auth key** của Band lấy từ tài khoản Xiaomi (xem [gadgetbridge.org](https://gadgetbridge.org/)). Mất kết nối Notify trong lúc thử.
  2. **Dùng lâu dài:** sửa Gadgetbridge (giấy phép AGPL, sửa cho riêng mình được) để chuyển luồng gia tốc/con quay sang BandMouse. BandMouse lo nhận cử chỉ, rồi vuốt hoặc di chuột. Đổi lại phải dùng Gadgetbridge thay Notify.
  3. **Hỏi Notify:** Notify có tích hợp Sleep as Android. Nếu Notify cũng dùng bài tập 810 cho Band 9 thì có thể nhờ nhà phát triển Notify mở dữ liệu này cho app khác.

### ❌ Lấy luồng từ Notify qua giao diện Sleep as Android: không dùng được (thử 16/12/2026)

Notify 24.3.0 đăng ký nhận các lệnh broadcast của Sleep as Android (`com.urbandroid.sleep.watch.START_TRACKING`, `STOP_TRACKING`, `SET_BATCH_SIZE`, `CHECK_CONNECTED`…), không cần quyền. Thử bằng adb:

```sh
adb shell am broadcast -a com.urbandroid.sleep.watch.START_TRACKING
adb shell am broadcast -a com.urbandroid.sleep.watch.SET_BATCH_SIZE --el SIZE 1
```

Kết quả (`dumpsys activity broadcasts history`):
- Notify trả về `com.urbandroid.sleep.watch.DATA_UPDATE` **gửi đích danh** `pkg=com.urbandroid.sleep`. App khác như BandMouse **không nhận được**.
- Đây là dữ liệu **tổng hợp** (giá trị lớn nhất theo lô vài giây), không phải 90 mẫu/giây. Quá chậm để nhận "hất cổ tay".
- Sleep as Android đang cài trên máy sẽ tự gửi `STOP_TRACKING` khi thấy dữ liệu mà nó không bật theo dõi, nên dừng luồng ngay.

Vậy app khác chỉ dùng được Notify để **bật/tắt** bài tập 810, không đọc được mẫu thô theo thời gian thực. File `sensors.csv` chỉ xuất ra **sau** khi đo xong. Chỉ còn hướng 2 (Gadgetbridge sửa lại) hoặc hướng 3 (nhờ nhà phát triển Notify thêm broadcast mẫu thô).

### 🟡 Đọc màn hình "Kiểm tra cảm biến" của Notify qua Trợ năng (thử 16/12/2026)

Notify → Sleep as Android → **Kiểm tra cảm biến** (`com.mc.xiaomi1/.ui.sensors.SensorsActivity`) vẽ gia tốc live. Dữ liệu đi từ tiến trình `:NotifyService` sang giao diện bằng broadcast nội bộ `1ccfd9ca-dcd6-46f1-832b-98f61da28399` (`pkg=com.mc.xiaomi1`), khoảng 3 gói/giây. App khác không nhận được broadcast này.

Nhưng 3 số trên đầu biểu đồ là `TextView` thật: `app:id/textViewLegendX`, `textViewLegendY`, `textViewLegendZ`. Dịch vụ Trợ năng của BandMouse đọc được:
- `uiautomator events` thấy `TYPE_WINDOW_CONTENT_CHANGED` đều **~100 ms một lần** (Android gộp sự kiện theo 100 ms), tức ~10 giá trị/giây.
- Giả lập trên `sensors_1.csv` (90 Hz, 47,8 s, ~58 cú hất): lấy mẫu 10 Hz vẫn bắt được **44–49/58 cú (76–84 %)** với ngưỡng đơn giản |a| − 9,8 > 5 m/s². Trễ thêm ~0,1–0,2 s.
- Màn hình Kiểm tra cảm biến phải **đang hiển thị**, nhưng ✅ **chia đôi màn hình** với TikTok vẫn chạy: TikTok đang dùng thì số của Notify vẫn cập nhật, Trợ năng vẫn đọc được (nhờ `flagRetrieveInteractiveWindows`).
- ✅ **Đã chạy trên điện thoại thật 16/12/2026** (BandMouse + Notify 24.3.0 + Band 9 fw 2.3.98): hất cổ tay → TikTok sang video tiếp. Cú vuốt rơi vào khung cửa sổ TikTok, không rơi vào đường chia.
- Đo thực tế: số trên màn hình cập nhật **~5–6 lần/giây** (không phải 10). Có lúc đứng vài giây khi tay để yên. Giả lập lại ở 5,5 lần/giây: ngưỡng 3,5 m/s² bắt ~79 % cú hất, ~10 % nhận nhầm. Đó là mặc định hiện tại.
- ❌ **Phân biệt hướng hất (lên/xuống): không tin cậy được** (thử 16/12/2026). Người dùng hất lên 5 lần rồi xuống 5 lần: chỉ 5/10 cú được nhận (3 cú khác lệch max 2,7–3,2, dưới ngưỡng). Vectơ chuyển động (a − trọng lực) của các cú lên/xuống không tách nhóm rõ, và tư thế cổ tay đổi giữa hai nhóm. Lý do gốc: ~6 mẫu/giây nghĩa là mỗi cú hất (~0,3 s, đi rồi bật về) chỉ được lấy 1–2 mẫu ở pha ngẫu nhiên, nên dấu của chuyển động gần như ngẫu nhiên. Giữ: **hất = video tiếp**; lùi dùng nút ⏮ trên màn hình Nhạc. Muốn có hướng thì cần luồng 90 Hz (hướng Gadgetbridge).


### ✅ Gadgetbridge sửa lại → BandMouse: chạy (16/12/2026)

Patch: `docs/gadgetbridge-bandmouse.patch` (Gadgetbridge `9293527`, 14/12/2026). BandMouse gửi `com.lanpv.bandmouse.motion.START` (Android 14: kèm `BroadcastOptions.setShareIdentityEnabled(true)`, Gadgetbridge chỉ nhận khi `getSentFromPackage()` là BandMouse). Gadgetbridge mở bài tập 810 trên Band đang kết nối (không cần chọn thiết bị Sleep as Android) và gửi từng gói 8/53 sang BandMouse (`motion.DATA`: `t`, `ax/ay/az`, `gx/gy/gz`).

- Đo trên máy thật: **~90 mẫu/giây** (268–316 mẫu mỗi ~3 s). Mỗi gói có một mẫu toàn 0 làm ranh giới, BandMouse bỏ qua.
- Ghép Band 9 vào Gadgetbridge: auth key = `encryptKey` trong log Mi Fitness (nút "Lấy mã Band từ file log" trong BandMouse). Phải tắt quyền "Thiết bị ở gần" của Notify và Mi Fitness (Android tự đánh thức chúng khi thấy Band). Band có lúc ngừng phát sóng sau khi đổi app, khởi động lại Band thì hết.
- ✅ **Phân biệt hất lên / hất xuống (90 Hz):** nhìn dấu của nhịp đầu tiên của |a| − 9,8. Hất lên: lực đo tăng trước. Hất xuống: tay gần như rơi tự do nên lực giảm trước. Không phụ thuộc cổ tay xoay hướng nào (hai nhóm thử có tư thế cổ tay khác hẳn nhau). Thử 16/12/2026 (6 lên + 6 xuống, có nhãn): **12/12 đúng**, ngưỡng phát hiện 4,5–6,5 đều vậy. Cách làm: khi |dev| vượt ngưỡng, lùi lại ~16 mẫu, lấy dấu mẫu đầu tiên có |dev| > 3,5. Lưu ý: nếu chỉ lấy mẫu vượt ngưỡng 5,5 thì hay sai, vì nhịp rơi tối đa chỉ −9,8 còn nhịp bật về thường mạnh hơn.
- Nhớ bật tự kết nối trong Gadgetbridge, nếu không thì sau khi cài đè Gadgetbridge sẽ không nối lại.

## 4. Những thứ chắc chắn không làm được trên Band 9

- Micro, loa, GPS, Wi-Fi: phần cứng không có.
- Sửa hoặc thay firmware: có chữ ký số, chưa ai bẻ được, dễ hỏng Band.
- Quick app chạy nền liên tục khi Band đã về mặt đồng hồ: Vela giới hạn.

## 5. Việc nên làm tiếp (theo thứ tự)

1. ~~Xác nhận luồng 8/53 trên Band 9~~ ✅ xong (16/12/2026, ~90 mẫu/giây).
2. ~~Lấy luồng qua Notify~~ ❌ Notify chỉ chuyển dữ liệu tổng hợp, đích danh cho Sleep as Android (xem trên).
3. Chọn một trong hai:
   - **a. Gadgetbridge sửa lại** (tự làm được ngay): thêm vào `XiaomiSleepAsAndroidManager` một broadcast gửi mẫu gia tốc/con quay cho `com.lanpv.bandmouse`, và nhận lệnh bật/tắt bài tập 810 từ BandMouse. Cần auth key của Band và phải bỏ Notify.
   - **b. Nhờ nhà phát triển Notify** thêm broadcast mẫu thô. Giữ được Notify nhưng phải chờ.
4. ✅ BandMouse đọc `textViewLegendX/Y/Z` của Notify qua Trợ năng: **đã chạy** (`NotifySensorReader.kt`, `FlickDetector.kt`). Đã thêm thanh độ nhạy 1–5. Phân biệt hướng: không làm được ở ~6 mẫu/giây (xem trên).
5. Song song: BandMouse thêm bộ nhận cử chỉ từ mẫu gia tốc (hất cổ tay → vuốt), thử trước bằng file `sensors.csv` đã có.
6. Nếu không làm được cả a lẫn b: giữ BandMouse 2.0 (vuốt, đọc báo, touchpad).

## Nguồn

- Tài liệu Vela quick app: https://iot.mi.com/vela/quickapp/zh/features/ (sensor, fetch, bluetooth, file…)
- Gadgetbridge: https://codeberg.org/Freeyourgadget/Gadgetbridge (`wear_fitness.proto`, `XiaomiSleepAsAndroidManager.java`, `XiaomiCoordinator.java`)
- MiBandBox: https://github.com/lkjhg10576/MiBandBox
- lvdong (thử thật trên Band 9): https://github.com/CarryPOi/lvdong
- Notify Maps: https://mibandnotify.com/xiaomi-mi-band/notify-maps.php
- Kết quả SensorProbe 1.0/1.1 trên Band của người dùng (ảnh chụp 11/12/2026)
