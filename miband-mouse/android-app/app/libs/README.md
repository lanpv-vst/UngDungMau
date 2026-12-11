# Thư viện Xiaomi Wear (không đưa lên git)

Có HAI bản cùng tên `xms-wearable-lib_1.4_release.aar`, cùng API, khác app đồng hành:

| Thư mục | Dùng khi Band nối qua | Tải tại |
|---|---|---|
| `libs/notify/` | **Notify for Xiaomi** (`com.mc.xiaomi1`) | http://www.mibandnotify.com/xiaomi-mi-band/xms/xms-wearable-lib_1.4_release.aar |
| `libs/mifitness/` | **Mi Fitness** (`com.mi.health` / `com.xiaomi.wearable`) | trong https://cdn.cnbj3-fusion.fds.api.mi-img.com/quickapp-vela/interconnect_dev_test_demo.zip |

```bash
mkdir -p notify mifitness
curl -L -o notify/xms-wearable-lib_1.4_release.aar \
  http://www.mibandnotify.com/xiaomi-mi-band/xms/xms-wearable-lib_1.4_release.aar
```

Chọn bản khi build (mặc định: notify):

    ./gradlew assembleDebug                      # bản cho Notify
    ./gradlew assembleDebug -Pcompanion=mifitness  # bản cho Mi Fitness
