plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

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
}
