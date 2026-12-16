package com.lanpv.bandmouse

import kotlin.math.abs
import kotlin.math.sqrt

/**
 * Nhận "hất cổ tay" từ mẫu gia tốc (m/s²).
 *
 * Cách làm: lấy độ lớn |a| = √(x²+y²+z²). Khi tay để yên |a| ≈ 9,8 (trọng lực) dù Band xoay hướng nào,
 * nên chỉ cần xem |a| lệch khỏi 9,8 bao nhiêu. Lệch quá [threshold] là một cú hất. Sau mỗi cú hất
 * nghỉ [refractoryMs] để không đếm nhịp tay bật về thành cú thứ hai.
 *
 * Thông số mặc định chỉnh trên file sensors_1.csv (Band 9, 90 mẫu/giây, lấy lại ở 10 mẫu/giây cho giống
 * luồng đọc từ màn hình Notify): bắt được ~88 % cú hất, ~5 % nhận nhầm.
 */
class FlickDetector(
    var threshold: Float = 4.5f,
    var refractoryMs: Long = 600,
) {
    private var lastFlick = Long.MIN_VALUE / 2

    /** Trả true nếu mẫu này là một cú hất. [tMs] tăng dần. */
    fun feed(tMs: Long, x: Float, y: Float, z: Float): Boolean {
        val dev = abs(sqrt(x * x + y * y + z * z) - G)
        if (dev <= threshold || tMs - lastFlick < refractoryMs) return false
        lastFlick = tMs
        return true
    }

    companion object {
        const val G = 9.81f
    }
}
