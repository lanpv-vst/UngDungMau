package com.lanpv.bandmouse

import android.Manifest
import android.annotation.SuppressLint
import android.bluetooth.BluetoothAdapter
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.os.Bundle
import android.widget.ArrayAdapter
import android.widget.Button
import android.widget.ListView
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat

@SuppressLint("MissingPermission")
class MainActivity : AppCompatActivity() {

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

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        tvHid = findViewById(R.id.tvHid)
        tvBand = findViewById(R.id.tvBand)
        tvLog = findViewById(R.id.tvLog)
        lvHosts = findViewById(R.id.lvHosts)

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

    override fun onStart() {
        super.onStart()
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
        tvHid.text = BridgeService.hidText
        tvBand.text = BridgeService.bandText
        tvLog.text = synchronized(BridgeService.log) { BridgeService.log.joinToString("\n") }
        val s = BridgeService.instance
        val names = if (s != null && hasPerms()) s.hid.bondedDevices().map { "${it.name ?: "?"}  (${it.address})" } else emptyList()
        lvHosts.adapter = ArrayAdapter(this, android.R.layout.simple_list_item_1, names)
    }

    private fun toast(s: String) = Toast.makeText(this, s, Toast.LENGTH_SHORT).show()
}
