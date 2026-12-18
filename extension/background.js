/* Nền: cài đặt, cấp phép, ghi Google Sheet, lưu kết quả. */
const DEFAULTS = {
  popupMinutes: 1, canhBaoTiepNhanH: 20, autoTiepNhanH: 22, intervalMin: 15,
  autoAccept: false, pushToSheet: false,
  sheetUrl: '', sheetToken: '', licenseUrl: '',
};

async function getSettings() {
  const { settings } = await chrome.storage.local.get('settings');
  return Object.assign({}, DEFAULTS, settings || {});
}

/** Mã máy: ngẫu nhiên, tạo một lần khi cài (tiện ích không đọc được serial BIOS như bản exe). */
async function getMachineId() {
  let { installId } = await chrome.storage.local.get('installId');
  if (!installId) {
    installId = crypto.randomUUID();
    await chrome.storage.local.set({ installId });
  }
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(installId));
  const hex = Array.from(new Uint8Array(buf)).map((b) => b.toString(16).padStart(2, '0')).join('');
  return hex.slice(0, 16).toUpperCase().replace(/(.{4})/g, '$1-').slice(0, 19);
}

const LICENSE_TTL = 12 * 3600 * 1000;         // kiểm tra lại sau 12 giờ
const OFFLINE_GRACE = 3 * 24 * 3600 * 1000;   // mất mạng: vẫn dùng được tối đa 3 ngày kể từ lần xác nhận cuối

async function checkLicense() {
  const S = await getSettings();
  const machineId = await getMachineId();
  if (!S.licenseUrl) return { licensed: true, machineId, note: 'Chưa bật cấp phép (chưa nhập địa chỉ máy chủ cấp phép)' };
  const { licenseCache } = await chrome.storage.local.get('licenseCache');
  const now = Date.now();
  if (licenseCache && licenseCache.id === machineId && licenseCache.licensed && now - licenseCache.at < LICENSE_TTL) {
    return { licensed: true, machineId, cached: true };
  }
  try {
    const url = S.licenseUrl + (S.licenseUrl.includes('?') ? '&' : '?') + 'id=' + encodeURIComponent(machineId);
    const r = await fetch(url, { redirect: 'follow' });
    const j = await r.json();
    const licensed = !!j.licensed;
    await chrome.storage.local.set({ licenseCache: { id: machineId, licensed, at: now, until: j.until || '' } });
    return { licensed, machineId, until: j.until || '', error: licensed ? '' : (j.message || 'Mã máy chưa có trong danh sách cấp phép') };
  } catch (e) {
    if (licenseCache && licenseCache.id === machineId && licenseCache.licensed && now - licenseCache.at < OFFLINE_GRACE) {
      return { licensed: true, machineId, offline: true };
    }
    return { licensed: false, machineId, error: 'Không kiểm tra được giấy phép: ' + e.message };
  }
}

async function pushSheet(rows) {
  const S = await getSettings();
  if (!S.sheetUrl || !S.sheetToken) return { ok: false, error: 'Chưa nhập địa chỉ Google Sheet/token trong Cài đặt' };
  try {
    const r = await fetch(S.sheetUrl, { method: 'POST', redirect: 'follow',
      headers: { 'Content-Type': 'text/plain;charset=utf-8' },
      body: JSON.stringify({ token: S.sheetToken, rows }) });
    return await r.json();
  } catch (e) { return { ok: false, error: e.message }; }
}

chrome.runtime.onMessage.addListener((msg, _sender, send) => {
  (async () => {
    switch (msg && msg.type) {
      case 'GET_SETTINGS': return send({ settings: await getSettings() });
      case 'SAVE_SETTINGS': await chrome.storage.local.set({ settings: msg.settings }); return send({ ok: true });
      case 'LICENSE': return send(await checkLicense());
      case 'MACHINE_ID': return send({ machineId: await getMachineId() });
      case 'PUSH_SHEET': return send(await pushSheet(msg.rows));
      case 'SAVE_RESULT': await chrome.storage.local.set({ lastResult: msg.result }); return send({ ok: true });
      case 'GET_RESULT': { const { lastResult } = await chrome.storage.local.get('lastResult'); return send({ result: lastResult || null }); }
      default: return send({});
    }
  })();
  return true;
});
