plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

// Có file SDK Xiaomi Wear (.aar) trong app/libs/ thì dùng BandLink thật, chưa có thì dùng bản giả
// để app vẫn build và thử được (Trợ năng, Bluetooth HID).
val hasXiaomiSdk = file("libs").listFiles()?.any { it.name.endsWith(".aar") } == true

android {
    // PHẢI trùng "package" trong band-app/src/manifest.json để kênh interconnect nhận ra nhau
    namespace = "com.lanpv.bandmouse"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.lanpv.bandmouse"
        minSdk = 28            // BluetoothHidDevice có từ Android 9
        targetSdk = 35
        versionCode = 1
        versionName = "1.0.0"
    }

    sourceSets["main"].java.srcDir(if (hasXiaomiSdk) "src/xiaomi/java" else "src/nosdk/java")

    buildTypes {
        release { isMinifyEnabled = false }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
}

dependencies {
    // Xiaomi Wear third-party SDK (file .aar tải từ trang dev.mi.com, đặt vào app/libs/)
    implementation(fileTree(mapOf("dir" to "libs", "include" to listOf("*.aar", "*.jar"))))
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("androidx.media:media:1.7.0")
}
