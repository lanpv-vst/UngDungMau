# Hướng dẫn build file `.apk` (điện thoại) và `.rpk` (Mi Band 9) trên Fedora Linux

Mọi lệnh dưới đây chạy trong **Terminal** của Fedora. Chỉ cần làm Phần 0 một lần.

---

## Phần 0 – Chuẩn bị (một lần)

```bash
# 1. Cài công cụ cần thiết
sudo dnf install -y git nodejs npm java-21-openjdk-devel unzip android-tools openssl

# 2. Tải mã nguồn
cd ~
git clone https://github.com/lanpv-vst/UngDungMau.git
cd UngDungMau
git checkout claude/stoic-thompson-kusxfv
cd miband-mouse
```

Kiểm tra: `node -v` (cần ≥ 18), `java -version` (cần ≥ 17), `adb version`.

---

## Phần 0b – Tạo khoá ký DÙNG CHUNG (bắt buộc để Band nói chuyện được với điện thoại)

Kênh interconnect của Xiaomi **chỉ hoạt động khi APK và .rpk ký cùng một chứng chỉ**.
Nếu khác chứng chỉ, SDK lặng lẽ từ chối và không báo lỗi gì; demo chính thức của Xiaomi cũng ký cả hai bằng một khoá.

```bash
cd ~/UngDungMau/miband-mouse
bash tools/make-keys.sh
```
Lệnh này tạo `band-app/sign/{debug,release}/*.pem` (ký .rpk) và `android-app/bandmouse.p12` + `keystore.properties` (ký APK).
**Cất kỹ các file này.** Nếu em dùng bộ khoá anh gửi kèm (`bandmouse-keys.zip`), giải nén vào thư mục `miband-mouse/`
thay vì chạy lệnh trên. Như vậy em build lại sau này vẫn khớp với các app đã cài.

---

## Phần 1 – Build file `.rpk` cho Mi Band 9

```bash
cd ~/UngDungMau/miband-mouse/band-app

# 1. Cài bộ công cụ Xiaomi Vela (aiot-toolkit) – chỉ lần đầu, mất ~30 giây
npm install

# 2. Build bản debug
npm run build
```

Kết quả: `band-app/dist/com.lanpv.bandmouse.debug.1.0.0.rpk` (~35 KB).

### (Tuỳ chọn) Bản release ký bằng khoá của riêng bạn
```bash
mkdir -p sign
openssl req -newkey rsa:2048 -nodes -keyout sign/private.pem \
  -x509 -days 3650 -subj "/CN=BandMouse" -out sign/certificate.pem
npm run release
```
Kết quả: `dist/com.lanpv.bandmouse.release.1.0.0.rpk`.
**Cất kỹ thư mục `sign/`** – các bản cập nhật sau phải ký cùng khoá này. Thư mục này đã được `.gitignore`, không bị đẩy lên GitHub.

### Chạy thử trên trình giả lập (không cần Band)
`npm start` rồi mở bằng **AIoT-IDE** của Xiaomi (bản dựa trên VS Code, có trình giả lập Vela):
https://iot.mi.com/vela/quickapp/zh/guide/start/use-ide.html

---

## Phần 2 – Build file `.apk` cho điện thoại

### Cách A – Bằng dòng lệnh (nhẹ, khuyên dùng)

```bash
# 1. Tải Android SDK (dòng lệnh) – chỉ lần đầu
mkdir -p ~/Android/Sdk/cmdline-tools && cd ~/Android/Sdk/cmdline-tools
curl -LO https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip
unzip -q commandlinetools-linux-*_latest.zip && mv cmdline-tools latest && rm commandlinetools-linux-*_latest.zip

# 2. Khai báo biến môi trường (thêm vào ~/.bashrc để lần sau khỏi gõ)
echo 'export ANDROID_HOME=$HOME/Android/Sdk' >> ~/.bashrc
echo 'export PATH=$PATH:$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools' >> ~/.bashrc
source ~/.bashrc

# 3. Chấp nhận giấy phép và cài các gói SDK cần thiết (~300 MB)
yes | sdkmanager --licenses
sdkmanager "platforms;android-35" "build-tools;35.0.0" "platform-tools"

# 4. Build APK
cd ~/UngDungMau/miband-mouse/android-app
echo "sdk.dir=$ANDROID_HOME" > local.properties
./gradlew assembleDebug
```

Lần đầu Gradle tải thêm khoảng 500 MB thư viện, mất vài phút.
Kết quả: `android-app/app/build/outputs/apk/debug/app-debug.apk`.

### Cách B – Bằng Android Studio (có giao diện)
```bash
flatpak install -y flathub com.google.AndroidStudio
flatpak run com.google.AndroidStudio
```
*Open* → chọn thư mục `miband-mouse/android-app` → chờ đồng bộ Gradle → menu **Build → Build App Bundle(s)/APK(s) → Build APK(s)**.

### Thêm SDK Xiaomi Wear (để app nối được với Band)
1. Tải bộ demo chính thức và lấy file `.aar`:
   ```bash
   cd ~/UngDungMau/miband-mouse/android-app/app/libs
   curl -LO https://cdn.cnbj3-fusion.fds.api.mi-img.com/quickapp-vela/interconnect_dev_test_demo.zip
   unzip -j interconnect_dev_test_demo.zip 'interconnect_dev_test_demo/libs/*.aar' -d .
   rm interconnect_dev_test_demo.zip
   ```
3. Chạy lại `./gradlew assembleDebug`.

Gradle tự nhận ra file `.aar`:
- **Có file** → app dùng kết nối Band thật (`src/xiaomi/`).
- **Chưa có** → app vẫn build và chạy được (thử Trợ năng, nút "Thử", Bluetooth HID với máy tính), nhưng báo "chưa có SDK Xiaomi Wear" và không nối được Band.

### (Tuỳ chọn) APK release có chữ ký
```bash
cd ~/UngDungMau/miband-mouse/android-app
keytool -genkeypair -v -keystore ~/bandmouse.jks -alias bandmouse \
  -keyalg RSA -keysize 2048 -validity 10000          # đặt mật khẩu, nhớ kỹ
./gradlew assembleRelease
$ANDROID_HOME/build-tools/35.0.0/zipalign -f 4 \
  app/build/outputs/apk/release/app-release-unsigned.apk BandMouse.apk
$ANDROID_HOME/build-tools/35.0.0/apksigner sign --ks ~/bandmouse.jks BandMouse.apk
```
Dùng cá nhân thì bản **debug** là đủ.

---

## Phần 3 – Cài APK lên điện thoại

**Qua cáp USB:**
1. Trên điện thoại: *Cài đặt → Giới thiệu điện thoại* → chạm 7 lần vào *Phiên bản HyperOS/MIUI* (hoặc *Số bản dựng*).
2. Vào *Tuỳ chọn nhà phát triển* → bật **Gỡ lỗi USB**. Máy Xiaomi bật thêm **Cài đặt qua USB**.
3. Cắm cáp vào máy Fedora rồi chạy:
   ```bash
   adb devices                 # điện thoại hỏi "Cho phép gỡ lỗi?" → Cho phép
   adb install -r android-app/app/build/outputs/apk/debug/app-debug.apk
   ```

**Không dùng cáp:** gửi file `.apk` sang điện thoại (Telegram, Zalo, Google Drive...), mở ra → cho phép *Cài ứng dụng không rõ nguồn gốc*.

Sau khi cài: mở BandMouse → **Bắt đầu** → **Bật Trợ năng** → chọn BandMouse → Bật.
Thử nút **"Thử (không cần Band)"** rồi mở TikTok trong 3 giây: video phải tự chuyển sang video tiếp.

---

## Phần 4 – Cài `.rpk` lên Mi Band 9

**Điều kiện để app trên Band nối được với điện thoại:**
1. Band phải được ghép đôi với **Mi Fitness (Xiaomi Mi Fitness / 小米运动健康)**. Kênh interconnect đi qua Mi Fitness.
   Notify for Xiaomi **không** chuyển tiếp kênh này. Nếu Notify đang giữ kết nối riêng với Band (không qua Mi Fitness),
   app trên Band sẽ không nối được. Chế độ nút nhạc vẫn dùng được với Notify.
2. APK và .rpk cùng chứng chỉ (Phần 0b).
3. Cùng tên gói `com.lanpv.bandmouse` ở cả hai phía (đã đặt sẵn).
4. Firmware: có báo cáo cho thấy firmware **Global** của Band 9 đã tắt dịch vụ cài app bên thứ ba,
   còn firmware **CN** (Trung Quốc) thì vẫn cài được. Anh chưa kiểm chứng điều này.

Kiểm tra trong app điện thoại: dòng **Band:** phải lần lượt hiện "Đã nối Band", rồi
"Đã nhận tin đầu tiên từ app BandMouse trên Band ✓" sau khi em mở BandMouse trên Band.


Xiaomi **chưa mở** việc cài app bên thứ ba lên Mi Band 9 cho người dùng thường. Hiện có các hướng sau:

| Cách | Ghi chú |
|---|---|
| **AIoT-IDE + tài khoản nhà phát triển Xiaomi** | Cách chính thức cho dev, cài thẳng lên thiết bị thật. Cần đăng ký trên iot.mi.com. |
| **Công cụ cộng đồng** (Gadgetbridge, AstroBox...) | Cài được `.rpk` lên Band. Chúng cần *auth key* của Band, và có thể phải ngắt kết nối Mi Fitness. |

⚠️ Kênh liên lạc Band ↔ app điện thoại đi qua **Mi Fitness**. Nếu dùng công cụ cộng đồng để cài, sau đó phải nối Band lại với Mi Fitness thì BandMouse mới nhận được lệnh từ Band.
Tôi chưa kiểm chứng được việc nối lại có giữ app đã cài hay không, vì cách hoạt động này phụ thuộc phiên bản firmware và công cụ. Hãy thử trước với một app nhỏ.

---

## Gặp lỗi thường gặp

| Lỗi | Cách sửa |
|---|---|
| `SDK location not found` | Tạo `android-app/local.properties` chứa `sdk.dir=/home/<tên-bạn>/Android/Sdk` |
| `Unsupported class file major version` | Dùng Java 17 hoặc 21: `sudo alternatives --config java` |
| `adb: no permissions` | Chạy `sudo usermod -aG plugdev $USER`, đăng xuất rồi đăng nhập lại, hoặc chạy `adb kill-server && sudo adb start-server` |
| `npm run build` báo thiếu `aiot` | Chạy lại `npm install` trong `band-app/` |
| App báo "không đăng ký được HID" | Điện thoại không hỗ trợ chế độ HID. Chế độ điều khiển điện thoại (Trợ năng) vẫn dùng bình thường |
