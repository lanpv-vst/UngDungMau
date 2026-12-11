package com.lanpv.bandmouse

import android.app.Application
import android.util.Log

/**
 * Ghi lại lỗi làm app bị đóng để lần mở sau hiện trong Nhật ký (người dùng chụp màn hình gửi).
 */
class App : Application() {
    override fun onCreate() {
        super.onCreate()
        val prev = Thread.getDefaultUncaughtExceptionHandler()
        Thread.setDefaultUncaughtExceptionHandler { t, e ->
            try {
                val trace = Log.getStackTraceString(e).lines().take(14).joinToString("\n")
                getSharedPreferences("cfg", MODE_PRIVATE).edit()
                    .putString("last_crash", "Luồng ${t.name}:\n$trace").commit()
            } catch (_: Throwable) {}
            prev?.uncaughtException(t, e)
        }
    }

    companion object {
        /** Lấy (và xoá) lỗi lần trước, nếu có. */
        fun takeLastCrash(app: android.content.Context): String? {
            val p = app.getSharedPreferences("cfg", MODE_PRIVATE)
            val s = p.getString("last_crash", null) ?: return null
            p.edit().remove("last_crash").apply()
            return s
        }
    }
}
