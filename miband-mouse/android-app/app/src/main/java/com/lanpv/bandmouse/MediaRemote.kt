package com.lanpv.bandmouse

import android.content.Context
import android.media.AudioAttributes
import android.media.AudioFormat
import android.media.AudioTrack
import android.os.SystemClock
import android.support.v4.media.MediaMetadataCompat
import android.support.v4.media.session.MediaSessionCompat
import android.support.v4.media.session.PlaybackStateCompat
import androidx.media.VolumeProviderCompat

/**
 * Điều khiển điện thoại bằng NÚT NHẠC có sẵn trên Mi Band – KHÔNG cần cài .rpk, KHÔNG cần SDK Xiaomi.
 *
 * BandMouse đăng ký một "trình phát nhạc" giả (MediaSession). Màn hình Nhạc trên Band
 * (qua Notify for Xiaomi, Mi Fitness, Gadgetbridge...) sẽ điều khiển trình phát này:
 *   ⏭  -> vuốt lên  (video tiếp / cuộn xuống)
 *   ⏮  -> vuốt xuống (video trước / cuộn lên)
 *   ⏯  -> chạm giữa màn hình (dừng/phát)    – chế độ Đọc báo: bật/tắt tự cuộn
 *   Âm lượng +/- (tuỳ chọn) -> cuộn ngắn lên/xuống
 */
class MediaRemote(private val ctx: Context) {

    enum class Profile { VIDEO, READ }

    private var session: MediaSessionCompat? = null
    private var silence: AudioTrack? = null
    private var profile = Profile.VIDEO
    private var autoOn = false
    private var lastAct = 0L

    val running: Boolean get() = session != null

    fun start(profile: Profile, useVolume: Boolean, keepPriority: Boolean) {
        stop()
        this.profile = profile
        val s = MediaSessionCompat(ctx, "BandMouseRemote")
        s.setCallback(callback)
        s.setMetadata(
            MediaMetadataCompat.Builder()
                .putString(MediaMetadataCompat.METADATA_KEY_TITLE,
                    if (profile == Profile.VIDEO) "BandMouse · Lướt video" else "BandMouse · Đọc báo")
                .putString(MediaMetadataCompat.METADATA_KEY_ARTIST,
                    if (profile == Profile.VIDEO) "⏭ tiếp  ⏮ trước  ⏯ dừng" else "⏭ cuộn xuống  ⏮ lên  ⏯ tự cuộn")
                .putLong(MediaMetadataCompat.METADATA_KEY_DURATION, 3_600_000)
                .build()
        )
        setPlaying(s)
        if (useVolume) {
            s.setPlaybackToRemote(object : VolumeProviderCompat(VOLUME_CONTROL_RELATIVE, 100, 50) {
                override fun onAdjustVolume(direction: Int) {
                    if (direction > 0) act("volup") else if (direction < 0) act("voldown")
                }
            })
        }
        s.isActive = true
        session = s
        if (keepPriority) startSilence()
        BridgeService.addLog("Điều khiển bằng nút nhạc: BẬT (${if (profile == Profile.VIDEO) "lướt video" else "đọc báo"})")
    }

    fun stop() {
        session?.run { isActive = false; release() }
        session = null
        silence?.run { try { stop() } catch (_: Exception) {}; release() }
        silence = null
    }

    /** Luôn báo "đang phát" để Band hiện nút ⏭ ⏮ ⏯ và ưu tiên trình phát này. */
    private fun setPlaying(s: MediaSessionCompat) {
        s.setPlaybackState(
            PlaybackStateCompat.Builder()
                .setActions(
                    PlaybackStateCompat.ACTION_PLAY or PlaybackStateCompat.ACTION_PAUSE or
                        PlaybackStateCompat.ACTION_PLAY_PAUSE or PlaybackStateCompat.ACTION_SKIP_TO_NEXT or
                        PlaybackStateCompat.ACTION_SKIP_TO_PREVIOUS or PlaybackStateCompat.ACTION_STOP
                )
                .setState(PlaybackStateCompat.STATE_PLAYING, 0, 1f, SystemClock.elapsedRealtime())
                .build()
        )
    }

    /**
     * Phát âm thanh câm (toàn số 0) để Android coi BandMouse là trình phát đang hoạt động,
     * nhờ đó nút nhạc trên Band được gửi đến BandMouse thay vì app khác.
     * Không xin "audio focus" nên không làm dừng tiếng TikTok/Facebook.
     */
    private fun startSilence() {
        val rate = 8000
        val frames = rate // 1 giây
        val t = AudioTrack.Builder()
            .setAudioAttributes(
                AudioAttributes.Builder()
                    .setUsage(AudioAttributes.USAGE_MEDIA)
                    .setContentType(AudioAttributes.CONTENT_TYPE_MUSIC).build()
            )
            .setAudioFormat(
                AudioFormat.Builder().setSampleRate(rate)
                    .setEncoding(AudioFormat.ENCODING_PCM_16BIT)
                    .setChannelMask(AudioFormat.CHANNEL_OUT_MONO).build()
            )
            .setTransferMode(AudioTrack.MODE_STATIC)
            .setBufferSizeInBytes(frames * 2)
            .build()
        t.write(ShortArray(frames), 0, frames)
        t.setLoopPoints(0, frames, -1)
        t.play()
        silence = t
    }

    private val callback = object : MediaSessionCompat.Callback() {
        override fun onSkipToNext() = act("next")
        override fun onSkipToPrevious() = act("prev")
        override fun onPlay() = act("toggle")
        override fun onPause() = act("toggle")
        override fun onStop() = act("toggle")
    }

    private fun act(what: String) {
        // chống bấm đúp do vài app gửi cả KeyEvent lẫn lệnh transport
        val now = SystemClock.elapsedRealtime()
        if (now - lastAct < 250) return
        lastAct = now
        session?.let { setPlaying(it) }

        val p = PhoneController.instance
        if (p == null) {
            BridgeService.addLog("Nút nhạc: $what – nhưng CHƯA bật Trợ năng")
            return
        }
        BridgeService.addLog("Nút nhạc: $what")
        when (profile) {
            Profile.VIDEO -> when (what) {
                "next" -> p.swipe("up", 0.5f, fast = true)
                "prev" -> p.swipe("down", 0.5f, fast = true)
                "toggle" -> p.tap()
                "volup" -> p.swipe("down", 0.25f, fast = false)
                "voldown" -> p.swipe("up", 0.25f, fast = false)
            }
            Profile.READ -> when (what) {
                "next" -> p.swipe("up", 0.45f, fast = false)
                "prev" -> p.swipe("down", 0.45f, fast = false)
                "toggle" -> { autoOn = !autoOn; p.autoScroll(if (autoOn) 2 else 0) }
                "volup" -> p.swipe("down", 0.2f, fast = false)
                "voldown" -> p.swipe("up", 0.2f, fast = false)
            }
        }
    }
}
