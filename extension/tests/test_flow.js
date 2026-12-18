// Mô phỏng DVC bằng fetch giả: Home (loopback) -> màn Tiếp nhận (XML một phần) -> đổi 1000 dòng -> bảng hồ sơ.
const assert = require('assert');
const { JSDOM } = require('jsdom');
global.DOMParser = new JSDOM('').window.DOMParser;
const A = require('../lib/adf.js');

const ORIGIN = 'https://dvc.vst.gov.vn';
let switched = false; const log = [];
const loopbackHome = '<script>var extraParams = {\'_adf.ctrl-state\':\'C1abc\'}; query = _addParam(query, "_afrLoop", "555");</script>';
const select = '<select name="j_id__ctru4:r1:0:soc5">' + [5, 10, 25, 1000].map((n, i) => `<option value="${i}"${i === 1 ? ' selected' : ''}>${n}</option>`).join('') + '</select>';
const row = (i, ma, st) => `<tr><td><span>${i + 1}</span></td><td>08/12/2026 10:4${i}</td><td id="j_id__ctru4:r1:0:pc1:t7:${i}:c">${ma}</td><td><img title="${st}"></td></tr>`;
const intakeXml = (rows) => '<?xml version="1.0" ?><?Adf-Rich-Response-Type ?><content action="/backend/faces/GNHSTiepNhanHoSo?_adf.ctrl-state=C1abc"><fragment><![CDATA[' +
  '<input type="hidden" name="javax.faces.ViewState" value="!vsX">' + select +
  '<div id="j_id__ctru4:r1:0:pc1:t7::db"><table>' + rows + '</table></div>]]></fragment></content>';

global.fetch = async (url, init) => {
  const u = new URL(url); log.push((init.method || 'GET') + ' ' + u.pathname);
  const res = (finalUrl, text) => ({ url: finalUrl, status: 200, text: async () => text });
  if (u.pathname === '/backend/faces/Home' && !u.search) return res(url, loopbackHome);
  if (u.pathname === '/backend/faces/Home') return res(url, '<html>Home</html>');
  if (u.pathname === '/backend/faces/GNHSTiepNhanHoSo' && (init.method || 'GET') === 'POST') {
    assert.ok(/j_id__ctru4%3Ar1%3A0%3Asoc5=3/.test(init.body), 'phải chọn mục 1000 (value 3): ' + init.body);
    assert.ok(init.headers['Adf-Rich-Message'] === 'true');
    switched = true; return res(url, '<ok/>');
  }
  if (u.pathname === '/backend/faces/GNHSTiepNhanHoSo') {
    return res(url, intakeXml(switched
      ? row(0, 'H26_1135084_05111203321', 'Chờ cán bộ kế toán tiếp nhận hồ sơ') + row(1, 'H26_1135084_05111203322', 'Cán bộ kế toán đã tiếp nhận hồ sơ')
      : ''));
  }
  throw new Error('URL lạ: ' + url);
};

(async () => {
  const r = await A.listIntake(ORIGIN);
  assert.strictEqual(r.ctrl, 'C1abc');
  assert.strictEqual(r.rows.length, 2);
  assert.strictEqual(r.rows[0].profile_id, 'H26_1135084_05111203321');
  assert.strictEqual(r.prefix, 'j_id__ctru4:r1:0');
  console.log('ok luồng đầy đủ:', log.join(' | '));
})().catch((e) => { console.error(e); process.exit(1); });
