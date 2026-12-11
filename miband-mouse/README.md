# BandMouse – Dùng Mi Band 9 điều khiển điện thoại (và máy tính)

**Mục đích chính:** đeo Mi Band 9 để điều khiển **chính chiếc điện thoại** của bạn: lướt TikTok, newsfeed Facebook,
đọc báo (tự cuộn), vuốt ảnh ngang/dọc, thả tim, Back/Home, con trỏ nổi.
**Phụ:** chuyển đích sang máy tính (Fedora Linux, Windows, macOS...) để dùng làm chuột/bàn phím Bluetooth.

## Cách nhanh nhất: dùng nút nhạc trên Band (Notify for Xiaomi / Mi Fitness) – không cần cài .rpk

BandMouse giả làm một **trình phát nhạc**. Màn hình **Nhạc** sẵn có trên Mi Band 9 (do Notify, Mi Fitness hoặc Gadgetbridge
điều khiển) sẽ bấm vào trình phát này, và BandMouse đổi các nút thành thao tác trên điện thoại:

| Nút nhạc trên Band | Chế độ **Lướt video** | Chế độ **Đọc báo / FB** |
|---|---|---|
| ⏭ | vuốt lên (video tiếp) | cuộn xuống nửa trang |
| ⏮ | vuốt xuống (video trước) | cuộn lên nửa trang |
| ⏯ | chạm giữa màn hình (dừng/phát) | bật/tắt tự cuộn |
| Âm lượng +/− (tuỳ chọn) | cuộn ngắn lên/xuống | cuộn ngắn lên/xuống |

Cài đặt:
1. Cài APK → mở BandMouse → bấm **Bắt đầu**.
2. Bật Trợ năng cho BandMouse (xem mục "Cài đặt bị hạn chế" bên dưới nếu bị chặn).
3. Trong Notify: bật **điều khiển nhạc** cho Band.
4. Trên Band mở **Nhạc** → sẽ thấy "BandMouse · Lướt video" → bấm ⏭.

Nếu đang có app nhạc khác (Spotify, YouTube...) phát thật, Band có thể điều khiển app đó thay vì BandMouse.
Khi đó hãy tạm dừng app nhạc kia, hoặc bật "Giữ ưu tiên".

## Lỗi "Chế độ cài đặt bị hạn chế" khi bật Trợ năng (Android 13+)

Android chặn quyền Trợ năng với app cài từ file tải về (Zalo, Drive, trình duyệt...). Cách mở:
1. Thử bật Trợ năng một lần (để hiện thông báo bị chặn) → OK.
2. **Cài đặt → Ứng dụng → BandMouse** (hoặc bấm nút "Bị báo cài đặt bị hạn chế?" trong app).
3. Bấm **⋮** ở góc trên bên phải → **Cho phép chế độ cài đặt bị hạn chế** → xác nhận bằng vân tay/mã PIN.
4. Quay lại **Hỗ trợ tiếp cận → BandMouse → Bật**.

Nếu không thấy nút ⋮: gỡ app rồi cài lại bằng `adb install` từ máy tính. App cài qua adb không bị chặn.

## Điều khiển điện thoại bằng app BandMouse trên Band (.rpk)

Trên điện thoại, BandMouse dùng **dịch vụ Trợ năng** của Android để tự thực hiện thao tác vuốt và chạm,
giống như ngón tay bạn chạm vào màn hình. Không cần root, không cần ghép đôi Bluetooth gì thêm.

Trang **📱 Lướt điện thoại** trên Band:

| Thao tác trên Band | Điện thoại làm gì | Dùng cho |
|---|---|---|
| Vuốt lên ở ô xanh / nút **▲ Tiếp** | vuốt lên | TikTok/Reels video tiếp, cuộn newsfeed xuống |
| Vuốt xuống / **▼ Trước** | vuốt xuống | video trước, cuộn lên |
| Vuốt trái/phải / **⇠ Ảnh  Ảnh ⇢** | vuốt ngang | lật ảnh album, story, tab |
| Chạm 1 lần | chạm giữa màn hình | dừng/phát video |
| Chạm 2 lần / **❤ Tim** | chạm đúp | thả tim TikTok/Instagram |
| **◀ Back  ⌂ Home  ▣ Đa nhiệm** | nút điều hướng | |
| **Tự cuộn** tắt/chậm/vừa/nhanh | tự cuộn đều | đọc báo, đọc truyện không chạm tay |
| **Hất cổ tay** (bật) | hất lên = video tiếp, hất xuống = video trước | xem TikTok rảnh tay |

Các trang khác khi đích là **điện thoại**:
- **Chuột bay / Touchpad**: hiện một **con trỏ nổi** màu xanh trên điện thoại. Click = chạm tại con trỏ,
  nút phải = nhấn giữ, kéo thả = vuốt từ điểm đầu tới điểm cuối, dải cuộn = cuộn chậm để đọc.
- **Bàn phím**: gõ vào ô đang nhập (ô tìm kiếm, bình luận...). ↵ = gửi/tìm, ⌫ = xoá (khi không ở ô nhập thì là Back).
- **Phím tắt/Media**: ◀ ▶ = vuốt ảnh, ↑ ↓ = cuộn, Esc = Back, ⊞ = Home, Alt+Tab = đa nhiệm, nút media/âm lượng điều khiển nhạc trên điện thoại.

Chuyển đích: trên Band chạm **⇄ Đích: Điện thoại/Máy tính** ở màn hình chính, hoặc chọn trong app điện thoại.

Ý tưởng giống **WearMouse** / **SWAMI** (biến đồng hồ Wear OS thành chuột, touchpad, bàn phím Bluetooth),
nhưng làm cho **Mi Band 9** (chạy Xiaomi Vela / HyperOS, ứng dụng dạng *quick app* JS).

## Vì sao (với máy tính) cần điện thoại làm trung gian?

Wear OS cho app dùng `BluetoothHidDevice` nên đồng hồ tự làm chuột được.
**Mi Band 9 thì không**: quick app trên Vela không được truy cập Bluetooth HID.
Do đó kiến trúc là:

```
 Mi Band 9 (quick app)            Điện thoại Android (app BandMouse)          Máy tính / TV / tablet
 ┌──────────────────────┐  BLE    ┌───────────────────────────────┐   BT HID  ┌──────────────┐
 │ con quay / gia tốc   │ ──────▶ │ BandLink (Xiaomi Wear SDK)    │ ────────▶ │ thấy 1 chuột │
 │ touchpad, bàn phím   │ inter-  │ CommandRouter → HidPeripheral │ (Android  │ + bàn phím   │
 │ phím tắt, media      │ connect │ (BluetoothHidDevice, mượt hoá)│  9 trở lên)│ + phím media │
 └──────────────────────┘ ◀────── └───────────────────────────────┘           └──────────────┘
                           trạng thái kết nối
```

Máy tính **không cần cài gì** – nó chỉ thấy một thiết bị Bluetooth tên "BandMouse".

## Tính năng trên Band

| Trang | Chức năng |
|---|---|
| **Chuột bay** | Xoay/gập cổ tay để di chuyển con trỏ (con quay hồi chuyển; tự chuyển sang chế độ nghiêng bằng gia tốc kế nếu máy không cho dùng con quay). Nút TRÁI (giữ lâu = kéo thả), PHẢI, cuộn ▲▼, Dừng/Chạy |
| **Touchpad** | Vuốt để di chuyển (có gia tốc), chạm = click, giữ = click phải, chạm 2 lần rồi kéo = kéo thả, dải bên phải để cuộn |
| **Bàn phím** | Kiểu SWAMI: lưới ký tự sắp theo tần suất (abc / ABC / 123 / ký hiệu), ⌫ ␣ ↵ |
| **Phím tắt/Media** | Trình chiếu (◀ ▶ F5 Esc), mũi tên, Tab, Enter, Alt+Tab, Ctrl+C/V/Z, Alt+F4, phát/dừng, bài trước/sau, âm lượng |
| **Cài đặt** | Độ nhạy 1–5, đảo trục ngang/dọc, hoán đổi trục, chọn cảm biến |

## Cấu trúc thư mục

```
miband-mouse/
├── band-app/                 Quick app Xiaomi Vela cho Mi Band 9 (192×490)
│   └── src/
│       ├── manifest.json
│       ├── app.ux            kết nối interconnect dùng chung + cài đặt
│       ├── common/motion.js  gom gói chuyển động, đường cong gia tốc
│       └── pages/            index, phone (lướt điện thoại), airmouse, touchpad, keyboard, keys, settings
└── android-app/              App Android (Kotlin) – cầu nối sang Bluetooth HID
    └── app/src/main/java/com/lanpv/bandmouse/
        ├── HidDescriptor.kt  report descriptor: bàn phím + chuột + media
        ├── HidPeripheral.kt  BluetoothHidDevice, làm mượt chuyển động 125 Hz
        ├── KeyMap.kt         ký tự → mã phím HID
        ├── BandLink.kt       Xiaomi Wear SDK (nhận/gửi tin với Band)
        ├── PhoneController.kt Trợ năng: vuốt/chạm/con trỏ nổi/tự cuộn trên chính điện thoại
        ├── CommandRouter.kt  giải mã lệnh JSON, chọn đích điện thoại / máy tính
        ├── BridgeService.kt  dịch vụ foreground
        └── MainActivity.kt   màn hình trạng thái, ghép đôi, thử nghiệm
```

## Giao thức Band → điện thoại (JSON)

| Lệnh | Ý nghĩa |
|---|---|
| `{t:'m', x, y}` | di chuyển tương đối |
| `{t:'b', b:'l'\|'r'\|'m', a:'c'\|'d'\|'u'}` | click / nhấn giữ / nhả |
| `{t:'w', v}` | cuộn |
| `{t:'k', c:'a'}` | gõ ký tự |
| `{t:'k', k:'ENTER', m:['CTRL']}` | phím đặc biệt + phím bổ trợ |
| `{t:'c', u:'PLAY'}` | media: PLAY, NEXT, PREV, VOLUP, VOLDOWN, MUTE |
| `{t:'g', d:'up'\|'down'\|'left'\|'right', f, s}` | vuốt trên điện thoại (hướng ngón tay, độ dài f, s=1 vuốt nhanh) |
| `{t:'tap'}` / `{t:'dtap'}` | chạm / chạm đúp |
| `{t:'nav', a:'back'\|'home'\|'recents'}` | điều hướng |
| `{t:'auto', v:0..3}` | tự cuộn |
| `{t:'tgt', v:'phone'\|'pc'}` | chọn đích |
| `{t:'hello'}` | hỏi trạng thái → điện thoại trả `{t:'st', tgt, acc, hid, host}` |

## Cài đặt

> Hướng dẫn build `.apk` / `.rpk` chi tiết từng bước trên Fedora: xem **[BUILD.md](BUILD.md)**.

### 1. App Android
0. Sau khi cài, vào **Cài đặt → Trợ năng → Ứng dụng đã tải → BandMouse → Bật** (hoặc bấm nút "Bật Trợ năng" trong app).
   Máy Xiaomi/HyperOS: nên vào *Cài đặt → Ứng dụng → BandMouse → Tiết kiệm pin → Không giới hạn* và bật *Tự khởi động*,
   nếu không hệ thống có thể tắt dịch vụ sau một lúc.
1. Tải **Xiaomi Wear third-party SDK** (`xms-wearable-lib_*.aar`) từ Xiaomi Developer, chép vào `android-app/app/libs/`.
2. Mở `android-app/` bằng Android Studio → Build → cài lên điện thoại (Android 9+, đã cài **Mi Fitness** và nối Band).
3. Mở app → **Bắt đầu** → cấp quyền Bluetooth.
4. (Chỉ khi muốn điều khiển máy tính) Bấm **Cho máy tính tìm thấy**, trên máy tính vào Bluetooth → thêm thiết bị → chọn tên điện thoại.
   Lần sau chỉ cần chạm vào tên máy tính trong danh sách để nối lại.
5. Nút **Thử (không cần Band)**: ở chế độ điện thoại sẽ tự vuốt lên sau 3 giây (mở TikTok để xem); ở chế độ máy tính sẽ vẽ hình vuông bằng con trỏ.

### Ghép với máy tính Fedora Linux

Fedora dùng BlueZ, nhận BandMouse như chuột + bàn phím Bluetooth thông thường, không cần driver.

**Cách 1 – GNOME/KDE:** Cài đặt → Bluetooth → bật → chọn tên điện thoại khi nó đang ở chế độ "Cho máy tính tìm thấy".

**Cách 2 – Terminal:**
```bash
bluetoothctl
  power on
  scan on            # chờ thấy tên điện thoại, ví dụ  XX:XX:XX:XX:XX:XX  Redmi Note 13
  pair XX:XX:XX:XX:XX:XX
  trust XX:XX:XX:XX:XX:XX      # để lần sau tự kết nối lại
  connect XX:XX:XX:XX:XX:XX
  scan off
```
Kiểm tra máy đã nhận thiết bị nhập liệu: `sudo libinput list-devices | grep -A3 BandMouse` hoặc `sudo evtest`.

Nếu ghép được mà không nối được, hoặc nối xong rớt ngay:
- `sudo systemctl restart bluetooth` rồi `connect` lại.
- Trong `/etc/bluetooth/input.conf`, giữ `ClassicBondedOnly=true` (mặc định) và nhớ đã `pair` + `trust`.
  Chỉ đặt `UserspaceHID=true` nếu vẫn lỗi trên BlueZ cũ, sau đó khởi động lại dịch vụ bluetooth.
- Trên điện thoại chạm vào tên máy Fedora trong danh sách "Máy tính đã ghép đôi" để điện thoại chủ động kết nối.


### 2. Quick app trên Band
```bash
cd band-app
npm install          # cài aiot-toolkit
npm run build        # tạo file .rpk trong dist/
```
Cài `.rpk` lên Mi Band 9 bằng AIoT-IDE của Xiaomi (chế độ nhà phát triển) hoặc bằng Gadgetbridge / công cụ sideload quick app.

> **Quan trọng:** `package` trong `band-app/src/manifest.json` và `applicationId` của app Android phải **trùng nhau**
> (`com.lanpv.bandmouse`), và chữ ký app Android phải được đăng ký với Xiaomi thì kênh interconnect mới mở.

## Mẹo sử dụng
- Đeo tay trái, màn hình hướng lên, cẳng tay chỉ về màn hình máy tính. Đeo tay phải mà ngược hướng → bật *Đảo trục ngang*.
- Bấm **Dừng** trên trang Chuột bay khi muốn hạ tay xuống mà con trỏ không chạy lung tung.
- Trễ tổng cộng khoảng 60–120 ms (Band → điện thoại → máy tính); điện thoại tự làm mượt để con trỏ không giật.

## Giới hạn đã biết
- **Mi Band 9 (firmware 2.3.98, đã thử trên máy thật): quick app KHÔNG đọc được cảm biến chuyển động.**
  Vela không có API con quay; `subscribeAccelerometer` có trong tài liệu nhưng không trả dữ liệu
  (thử import/require, mọi interval: n=0, không lỗi). Vì vậy "Hất cổ tay" và "Chuột bay" không dùng được trên Band 9.
  Dùng thay: vùng vuốt/chạm, Touchpad, nút ⏭ ⏮ của màn hình Nhạc. Trang Cài đặt → Kiểm tra cảm biến để thử trên firmware khác.
- Một số app (ngân hàng, vài trò chơi) chặn thao tác từ Trợ năng; TikTok, Facebook, YouTube, Chrome, báo điện tử thì dùng bình thường.
- Gõ chữ vào điện thoại thay cả nội dung ô nhập (cách Trợ năng hoạt động); ô nhập rất dài có thể bị nhảy con trỏ về cuối.
- Một số điện thoại (vài máy Samsung/Xiaomi đời cũ) tắt profile `HID_DEVICE` → app sẽ báo "không đăng ký được HID".
- Tên lớp trong SDK Xiaomi Wear có thể khác giữa các phiên bản; chỉ cần sửa `BandLink.kt`.
- Quyền dùng con quay cho quick app tuỳ firmware; nếu không có, app tự dùng chế độ nghiêng (gia tốc kế).
- Bàn phím gửi theo bố cục US, chưa gõ trực tiếp tiếng Việt có dấu (dùng Unikey/Telex trên máy tính để gõ).
