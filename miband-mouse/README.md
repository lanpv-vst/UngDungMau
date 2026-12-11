# BandMouse – Chuột con quay, touchpad và bàn phím trên Xiaomi Smart Band 9

Ý tưởng giống **WearMouse** / **SWAMI** (biến đồng hồ Wear OS thành chuột, touchpad, bàn phím Bluetooth),
nhưng làm cho **Mi Band 9** (chạy Xiaomi Vela / HyperOS, ứng dụng dạng *quick app* JS).

## Vì sao cần điện thoại làm trung gian?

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
│       └── pages/            index, airmouse, touchpad, keyboard, keys, settings
└── android-app/              App Android (Kotlin) – cầu nối sang Bluetooth HID
    └── app/src/main/java/com/lanpv/bandmouse/
        ├── HidDescriptor.kt  report descriptor: bàn phím + chuột + media
        ├── HidPeripheral.kt  BluetoothHidDevice, làm mượt chuyển động 125 Hz
        ├── KeyMap.kt         ký tự → mã phím HID
        ├── BandLink.kt       Xiaomi Wear SDK (nhận/gửi tin với Band)
        ├── CommandRouter.kt  giải mã lệnh JSON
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
| `{t:'hello'}` | hỏi trạng thái → điện thoại trả `{t:'st', hid, host}` |

## Cài đặt

### 1. App Android
1. Tải **Xiaomi Wear third-party SDK** (`xms-wearable-lib_*.aar`) từ Xiaomi Developer, chép vào `android-app/app/libs/`.
2. Mở `android-app/` bằng Android Studio → Build → cài lên điện thoại (Android 9+, đã cài **Mi Fitness** và nối Band).
3. Mở app → **Bắt đầu** → cấp quyền Bluetooth.
4. Bấm **Cho máy tính tìm thấy**, trên máy tính vào Bluetooth → thêm thiết bị → chọn tên điện thoại.
   Lần sau chỉ cần chạm vào tên máy tính trong danh sách để nối lại.
5. Nút **Thử chuột** vẽ một hình vuông bằng con trỏ – kiểm tra HID mà chưa cần Band.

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
- Một số điện thoại (vài máy Samsung/Xiaomi đời cũ) tắt profile `HID_DEVICE` → app sẽ báo "không đăng ký được HID".
- Tên lớp trong SDK Xiaomi Wear có thể khác giữa các phiên bản; chỉ cần sửa `BandLink.kt`.
- Quyền dùng con quay cho quick app tuỳ firmware; nếu không có, app tự dùng chế độ nghiêng (gia tốc kế).
- Bàn phím gửi theo bố cục US, chưa gõ trực tiếp tiếng Việt có dấu (dùng Unikey/Telex trên máy tính để gõ).
