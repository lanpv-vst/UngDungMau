#!/usr/bin/env bash
# Tạo MỘT bộ khoá dùng chung để ký cả APK (điện thoại) và .rpk (Mi Band).
# Kênh interconnect của Xiaomi chỉ hoạt động khi APK và .rpk cùng chứng chỉ.
#
#   bash tools/make-keys.sh            (chạy từ thư mục miband-mouse)
#
# Tạo ra:
#   band-app/sign/release/private.pem, certificate.pem   -> ký .rpk  (npm run release)
#   band-app/sign/debug/  (bản sao)                       -> ký .rpk  (npm run build)
#   android-app/bandmouse.p12 + keystore.properties       -> ký APK
# CẤT KỸ các file này (đã .gitignore). Mất khoá = phải cài lại cả 2 app với khoá mới.
set -euo pipefail
cd "$(dirname "$0")/.."
PASS="${1:-bandmouse}"
if [ -f band-app/sign/release/private.pem ]; then
  echo "Đã có khoá ở band-app/sign/release – không tạo lại."; exit 0
fi
mkdir -p band-app/sign/release band-app/sign/debug
openssl req -newkey rsa:2048 -nodes -sha256 -x509 -days 10000 \
  -subj "/CN=BandMouse/O=BandMouse" \
  -keyout band-app/sign/release/private.pem -out band-app/sign/release/certificate.pem
cp band-app/sign/release/*.pem band-app/sign/debug/
openssl pkcs12 -export -name bandmouse -passout "pass:$PASS" \
  -inkey band-app/sign/release/private.pem -in band-app/sign/release/certificate.pem \
  -out android-app/bandmouse.p12
cat > android-app/keystore.properties <<P
storeFile=bandmouse.p12
storePassword=$PASS
keyAlias=bandmouse
keyPassword=$PASS
P
echo "Xong. Vân tay chứng chỉ (APK và .rpk phải giống nhau):"
openssl x509 -in band-app/sign/release/certificate.pem -noout -fingerprint -sha256
