package com.lanpv.bandmouse

import android.Manifest
import android.annotation.SuppressLint
import android.bluetooth.BluetoothAdapter
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.os.Bundle
import android.provider.Settings
import android.widget.CompoundButton
import android.widget.RadioGroup
import android.widget.SeekBar
import android.net.Uri
import android.widget.ArrayAdapter
import android.widget.Button
import android.widget.ListView
import android.widget.TextView
import android.widget.Toast
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat

@SuppressLint("MissingPermission")
class MainActivity : AppCompatActivity() {

    private lateinit var tvAcc: TextView
    private lateinit var rgTarget: RadioGroup
    private lateinit var tvHid: TextView
    private lateinit var tvBand: TextView
    private lateinit var tvLog: TextView
    private lateinit var lvHosts: ListView
    private val refresh: () -> Unit = { render() }

    private val needed: Array<String>
        get() = if (Build.VERSION.SDK_INT >= 31) arrayOf(
            Manifest.permission.BLUETOOTH_CONNECT,
            Manifest.permission.BLUETOOTH_ADVERTISE,
            Manifest.permission.BLUETOOTH_SCAN
        ) + (if (Build.VERSION.SDK_INT >= 33) arrayOf(Manifest.permission.POST_NOTIFICATIONS) else emptyArray())
        else emptyArray()

    /** Chọn file log Mi Fitness (.zip hoặc .log) → tìm mã Band → chép vào bộ nhớ tạm. */
    private val pickLog = registerForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) findAuthKey(uri)
    }

    private fun findAuthKey(uri: Uri) {
        toast("Đang tìm mã trong file…")
        Thread {
            val res = try {
                val type = contentResolver.getType(uri) ?: ""
                val isZip = type.contains("zip") || (uri.lastPathSegment ?: "").endsWith(".zip", true)
                contentResolver.openInputStream(uri)?.let { AuthKeyFinder.scan(it, isZip) } ?: emptyList()
            } catch (e: Exception) {
                runOnUiThread { toast("Không đọc được file: ${e.message}") }
                return@Thread
            }
            runOnUiThread { showAuthKeys(res) }
        }.start()
    }

    private fun showAuthKeys(found: List<AuthKeyFinder.Found>) {
        if (found.isEmpty()) {
            AlertDialog.Builder(this).setTitle("Không thấy mã")
                .setMessage("File này không có dòng \"encryptKey\". Mở Mi Fitness (đã ghép Band) → Hồ sơ → Giới thiệu → bấm nhiều lần vào logo để xuất log, rồi chọn lại file zip đó.")
                .setPositiveButton("OK", null).show()
            return
        }
        val labels = found.map { f ->
            "${f.name ?: f.model ?: "Thiết bị"} · ${AuthKeyFinder.mask(f.key)}"
        }.toTypedArray()
        AlertDialog.Builder(this).setTitle("Chọn Band để chép mã")
            .setItems(labels) { _, i -> copyKey(found[i]) }
            .setNegativeButton("Huỷ", null).show()
    }

    private fun copyKey(f: AuthKeyFinder.Found) {
        val cm = getSystemService(CLIPBOARD_SERVICE) as android.content.ClipboardManager
        val clip = android.content.ClipData.newPlainText("Auth key", "0x" + f.key)
        if (Build.VERSION.SDK_INT >= 33) {
            clip.description.extras = android.os.PersistableBundle().apply {
                putBoolean(android.content.ClipDescription.EXTRA_IS_SENSITIVE, true)
            }
        }
        cm.setPrimaryClip(clip)
        AlertDialog.Builder(this).setTitle("Đã chép mã ${AuthKeyFinder.mask(f.key)}")
            .setMessage("Mở Gadgetbridge → nút + → giữ lâu tên Band → Auth key → dán. Đừng gửi mã này cho người khác.")
            .setPositiveButton("OK", null).show()
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        tvAcc = findViewById(R.id.tvAcc)
        rgTarget = findViewById(R.id.rgTarget)
        tvHid = findViewById(R.id.tvHid)
        findViewById<Button>(R.id.btnAcc).setOnClickListener {
            toast("Chọn BandMouse → Bật")
            startActivity(Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS))
        }
        findViewById<Button>(R.id.btnRestricted).setOnClickListener {
            toast("Bấm ⋮ góc trên phải → Cho phép chế độ cài đặt bị hạn chế")
            startActivity(Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:$packageName")))
        }
        setupMediaControls()
        rgTarget.check(if (getSharedPreferences("cfg", MODE_PRIVATE).getString("target", "phone") == "pc") R.id.rbPc else R.id.rbPhone)
        rgTarget.setOnCheckedChangeListener { _, id ->
            val t = if (id == R.id.rbPc) CommandRouter.Target.PC else CommandRouter.Target.PHONE
            val s = BridgeService.instance
            if (s != null) s.target = t
            else getSharedPreferences("cfg", MODE_PRIVATE).edit().putString("target", if (t == CommandRouter.Target.PC) "pc" else "phone").apply()
        }
        tvBand = findViewById(R.id.tvBand)
        tvLog = findViewById(R.id.tvLog)
        lvHosts = findViewById(R.id.lvHosts)

        findViewById<Button>(R.id.btnAuthKey).setOnClickListener {
            pickLog.launch(arrayOf("application/zip", "application/x-zip-compressed", "text/plain", "application/octet-stream"))
        }
        findViewById<Button>(R.id.btnStart).setOnClickListener { startBridge() }
        findViewById<Button>(R.id.btnStop).setOnClickListener {
            stopService(Intent(this, BridgeService::class.java))
        }
        findViewById<Button>(R.id.btnDiscover).setOnClickListener {
            startActivity(Intent(BluetoothAdapter.ACTION_REQUEST_DISCOVERABLE)
                .putExtra(BluetoothAdapter.EXTRA_DISCOVERABLE_DURATION, 120))
        }
        findViewById<Button>(R.id.btnBand).setOnClickListener {
            BridgeService.instance?.connectBand() ?: toast("Hãy bấm Bắt đầu trước")
        }
        findViewById<Button>(R.id.btnTest).setOnClickListener {
            val s = BridgeService.instance ?: return@setOnClickListener toast("Chưa chạy")
            if (s.target == CommandRouter.Target.PHONE) {
                // thử: sau 3 giây vuốt lên 1 lần (hãy mở TikTok/Facebook trong lúc chờ)
                toast("3 giây nữa sẽ vuốt lên – mở TikTok/Facebook đi")
                window.decorView.postDelayed({ s.inject("""{"t":"g","d":"up","f":0.5,"s":1}""") }, 3000)
                return@setOnClickListener
            }
            // vẽ một hình vuông nhỏ bằng con trỏ để thử HID mà không cần Band
            listOf("""{"t":"m","x":60,"y":0}""", """{"t":"m","x":0,"y":60}""",
                   """{"t":"m","x":-60,"y":0}""", """{"t":"m","x":0,"y":-60}""").forEach(s::inject)
        }
        lvHosts.setOnItemClickListener { _, _, pos, _ ->
            val s = BridgeService.instance ?: return@setOnItemClickListener toast("Hãy bấm Bắt đầu trước")
            val dev = s.hid.bondedDevices()[pos]
            s.hid.connect(dev)
            toast("Đang nối ${dev.name}...")
        }
    }

    private fun setupMediaControls() {
        val c = getSharedPreferences("cfg", MODE_PRIVATE)
        val apply = { BridgeService.instance?.applyMedia(); Unit }
        fun bindSwitch(id: Int, key: String, def: Boolean) {
            val sw = findViewById<CompoundButton>(id)
            sw.isChecked = c.getBoolean(key, def)
            sw.setOnCheckedChangeListener { _, on -> c.edit().putBoolean(key, on).apply(); apply() }
        }
        bindSwitch(R.id.swMedia, "media_on", true)
        bindSwitch(R.id.swMediaVol, "media_vol", false)
        bindSwitch(R.id.swMediaKeep, "media_keep", true)
        findViewById<CompoundButton>(R.id.swFlick).apply {
            isChecked = c.getBoolean("flick_on", false)
            setOnCheckedChangeListener { _, on ->
                c.edit().putBoolean("flick_on", on).apply()
                PhoneController.instance?.applyFlick()
            }
        }
        bindSwitch(R.id.swFlickLog, "flick_log", false)
        findViewById<CompoundButton>(R.id.swFlickDir).apply {
            isChecked = c.getBoolean("flick_dir", true)
            setOnCheckedChangeListener { _, on -> c.edit().putBoolean("flick_dir", on).apply() }
        }
        val tvLevel = findViewById<TextView>(R.id.tvFlickLevel)
        val levelText = { l: Int -> "Độ nhạy: $l (1 = phải hất mạnh, 5 = hất nhẹ cũng nhận)" }
        findViewById<SeekBar>(R.id.sbFlick).apply {
            val l0 = c.getInt("flick_level", 4)
            progress = l0 - 1; tvLevel.text = levelText(l0)
            setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
                override fun onProgressChanged(sb: SeekBar?, p: Int, fromUser: Boolean) {
                    tvLevel.text = levelText(p + 1)
                    if (fromUser) { c.edit().putInt("flick_level", p + 1).apply(); PhoneController.instance?.applyFlick() }
                }
                override fun onStartTrackingTouch(sb: SeekBar?) {}
                override fun onStopTrackingTouch(sb: SeekBar?) {}
            })
        }
        val rg = findViewById<RadioGroup>(R.id.rgProfile)
        rg.check(if (c.getString("media_profile", "video") == "read") R.id.rbRead else R.id.rbVideo)
        rg.setOnCheckedChangeListener { _, id ->
            c.edit().putString("media_profile", if (id == R.id.rbRead) "read" else "video").apply(); apply()
        }
    }

    override fun onStart() {
        super.onStart()
        App.takeLastCrash(this)?.let { BridgeService.addLog("⚠ LẦN TRƯỚC APP BỊ ĐÓNG DO LỖI – chụp màn hình gửi anh:\n$it") }
        BridgeService.addListener(refresh)
        render()
    }

    override fun onStop() {
        BridgeService.removeListener(refresh)
        super.onStop()
    }

    private fun hasPerms() = needed.all {
        ContextCompat.checkSelfPermission(this, it) == PackageManager.PERMISSION_GRANTED
    }

    private fun startBridge() {
        if (!hasPerms()) {
            ActivityCompat.requestPermissions(this, needed, 1)
            return
        }
        BridgeService.start(this)
        window.decorView.postDelayed({ render() }, 800)
    }

    override fun onRequestPermissionsResult(rc: Int, perms: Array<out String>, res: IntArray) {
        super.onRequestPermissionsResult(rc, perms, res)
        if (hasPerms()) startBridge() else toast("Cần cấp quyền Bluetooth")
    }

    private fun render() {
        tvAcc.text = if (PhoneController.enabled) "Trợ năng: ĐÃ BẬT ✓" else "Trợ năng: CHƯA BẬT – Band chưa điều khiển được điện thoại"
        tvHid.text = BridgeService.hidText
        tvBand.text = BridgeService.bandText
        tvLog.text = synchronized(BridgeService.log) { BridgeService.log.joinToString("\n") }
        val s = BridgeService.instance
        val names = if (s != null && hasPerms()) s.hid.bondedDevices().map { "${it.name ?: "?"}  (${it.address})" } else emptyList()
        lvHosts.adapter = ArrayAdapter(this, android.R.layout.simple_list_item_1, names)
    }

    private fun toast(s: String) = Toast.makeText(this, s, Toast.LENGTH_SHORT).show()
}
