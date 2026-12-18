const $ = (id) => document.getElementById(id);
const send = (m) => new Promise((r) => chrome.runtime.sendMessage(m, (x) => r(x || {})));

function show(res) {
  const s = $('stats'); s.innerHTML = '';
  if (!res) { s.textContent = 'Chưa có kết quả. Mở trang DVC rồi bấm "Kiểm tra ngay".'; return; }
  const add = (t, c) => { const d = document.createElement('div'); d.textContent = t; if (c) d.className = c; s.appendChild(d); };
  add('Lần kiểm tra: ' + res.at);
  add('Tổng: ' + res.total + ' hồ sơ');
  for (const [k, v] of Object.entries(res.stats || {})) add('  + ' + k + ': ' + v);
  add(res.warnTiepNhan ? 'Sắp hết hạn tiếp nhận: ' + res.warnTiepNhan : 'Không có hồ sơ sắp hết hạn tiếp nhận', res.warnTiepNhan ? 'warn' : 'ok');
  if (res.pushed) add(res.pushed);
}

async function init() {
  const { result } = await send({ type: 'GET_RESULT' });
  show(result);
  const lic = await send({ type: 'LICENSE' });
  $('lic').textContent = 'Mã máy: ' + lic.machineId + ' — ' + (lic.licensed ? 'đã cấp phép' + (lic.note ? ' (' + lic.note + ')' : '') : 'CHƯA cấp phép');
}

$('idvc').onclick = async () => {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab || !/dvc\.vst\.gov\.vn|tracuudvc\.vst\.gov\.vn/.test(tab.url || '')) { $('msg').textContent = 'Hãy mở trang DVC (đã đăng nhập) ở thẻ hiện tại rồi bấm lại.'; return; }
  chrome.tabs.sendMessage(tab.id, { type: 'OPEN_IDVC' }, () => {
    if (chrome.runtime.lastError) { $('msg').textContent = 'Chưa kết nối được với trang. Tải lại trang DVC (F5) rồi thử lại.'; return; }
    window.close();
  });
};
$('opt').onclick = () => chrome.runtime.openOptionsPage();
$('check').onclick = async () => {
  $('msg').textContent = 'Đang kiểm tra...';
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab || !/dvc\.vst\.gov\.vn|tracuudvc\.vst\.gov\.vn/.test(tab.url || '')) {
    $('msg').textContent = 'Hãy mở trang DVC (đã đăng nhập) ở thẻ hiện tại rồi bấm lại.'; return;
  }
  chrome.tabs.sendMessage(tab.id, { type: 'CHECK_NOW' }, async (res) => {
    if (chrome.runtime.lastError) { $('msg').textContent = 'Chưa kết nối được với trang. Tải lại trang DVC (F5) rồi thử lại.'; return; }
    $('msg').textContent = res && res.ok ? 'Xong.' : 'Lỗi: ' + ((res && res.error) || 'không rõ');
    const { result } = await send({ type: 'GET_RESULT' }); show(result);
  });
};
init();
