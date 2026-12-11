import java.util.Properties

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

// Có file SDK Xiaomi Wear (.aar) trong app/libs/ thì dùng BandLink thật, chưa có thì dùng bản giả
// để app vẫn build và thử được (Trợ năng, Bluetooth HID).
// Chọn thư viện theo app đồng hành: -Pcompanion=notify (mặc định) hoặc -Pcompanion=mifitness
val companion = (project.findProperty("companion") as String?) ?: "notify"
val xiaomiAars = file("libs/$companion").listFiles()?.filter { it.name.endsWith(".aar") } ?: emptyList()
val hasXiaomiSdk = xiaomiAars.isNotEmpty()

// Khoá ký dùng chung với .rpk (tạo bằng tools/make-keys.sh). Không có thì dùng khoá debug mặc định
// -> app vẫn chạy, nhưng Band KHÔNG nối được qua interconnect.
val keyProps = Properties().apply {
    rootProject.file("keystore.properties").takeIf { it.exists() }?.inputStream()?.use { load(it) }
}

android {
    // PHẢI trùng "package" trong band-app/src/manifest.json để kênh interconnect nhận ra nhau
    namespace = "com.lanpv.bandmouse"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.lanpv.bandmouse"
        minSdk = 28            // BluetoothHidDevice có từ Android 9
        targetSdk = 35
        versionCode = 4
        versionName = "1.4.0-$companion"
    }

    if (keyProps.getProperty("storeFile") != null) {
        signingConfigs.create("shared") {
            storeFile = rootProject.file(keyProps.getProperty("storeFile"))
            storePassword = keyProps.getProperty("storePassword")
            keyAlias = keyProps.getProperty("keyAlias")
            keyPassword = keyProps.getProperty("keyPassword")
            storeType = "pkcs12"
        }
    }

    sourceSets["main"].java.srcDir(if (hasXiaomiSdk) "src/xiaomi/java" else "src/nosdk/java")

    buildTypes {
        release {
            isMinifyEnabled = false
            signingConfigs.findByName("shared")?.let { signingConfig = it }
        }
        debug {
            signingConfigs.findByName("shared")?.let { signingConfig = it }
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
    buildFeatures { buildConfig = true }
}

dependencies {
    // Xiaomi Wear third-party SDK (file .aar tải từ trang dev.mi.com, đặt vào app/libs/)
    // dùng files() thay vì fileTree(): fileTree với .aar có lúc không được đóng gói vào dex
    xiaomiAars.forEach { implementation(files(it)) }
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("androidx.media:media:1.7.0")
}
