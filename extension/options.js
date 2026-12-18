const $ = (id) => document.getElementById(id);
const send = (m) => new Promise((r) => chrome.runtime.sendMessage(m, (x) => r(x || {})));
const NUM = ['intervalMin', 'popupMinutes', 'canhBaoTiepNhanH', 'autoTiepNhanH'];
const TXT = ['sheetUrl', 'sheetToken', 'licenseUrl'];
const CHK = ['autoAccept', 'pushToSheet'];
(async () => {
  const { settings } = await send({ type: 'GET_SETTINGS' });
  NUM.forEach((k) => { $(k).value = settings[k]; });
  TXT.forEach((k) => { $(k).value = settings[k] || ''; });
  CHK.forEach((k) => { $(k).checked = !!settings[k]; });
  $('mid').textContent = (await send({ type: 'MACHINE_ID' })).machineId;
})();
$('save').onclick = async () => {
  const s = {};
  NUM.forEach((k) => { s[k] = Math.max(1, parseInt($(k).value, 10) || 1); });
  TXT.forEach((k) => { s[k] = $(k).value.trim(); });
  CHK.forEach((k) => { s[k] = $(k).checked; });
  await send({ type: 'SAVE_SETTINGS', settings: s });
  const tabs = await chrome.tabs.query({ url: ['https://dvc.vst.gov.vn/*', 'https://tracuudvc.vst.gov.vn/*'] });
  tabs.forEach((t) => chrome.tabs.sendMessage(t.id, { type: 'RESCHEDULE' }, () => void chrome.runtime.lastError));
  $('st').textContent = 'Đã lưu';
  setTimeout(() => { $('st').textContent = ''; }, 2500);
};
