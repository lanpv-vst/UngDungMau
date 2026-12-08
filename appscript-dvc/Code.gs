/**
 * Nhận danh sách hồ sơ DVC từ script chạy trên máy (dvc-local/dvc_to_sheet.py)
 * và ghi vào Google Sheet. Apps Script KHÔNG gọi cổng DVC (cổng chỉ vào được từ mạng nội bộ).
 *
 * Bảo mật: mọi POST phải có đúng TOKEN. Đặt TOKEN bên dưới (chuỗi ngẫu nhiên dài),
 * và dùng cùng giá trị trong dvc-local/config.json.
 */
var TOKEN = 'DAT_TOKEN_BI_MAT_O_DAY';
var SHEET_TITLE = 'DVC - Hồ sơ chờ tiếp nhận';
var HEADERS = ['STT', 'Mã hồ sơ', 'Trạng thái', 'Ngày gửi', 'Cập nhật lúc'];

function doGet() {
  return json_({ ok: true, message: 'DVC intake receiver. Dùng POST kèm token.' });
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(30000);
    var body = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (!body.token || !safeEqual_(String(body.token), TOKEN)) throw new Error('Sai token');
    var rows = body.rows;
    if (!Array.isArray(rows)) throw new Error('Thiếu rows');
    if (rows.length > 5000) throw new Error('Quá nhiều dòng (>5000)');

    var ss = getSpreadsheet_();
    var now = Utilities.formatDate(new Date(), 'Asia/Ho_Chi_Minh', 'dd/MM/yyyy HH:mm:ss');
    var all = rows.map(function (r) {
      return [String(r.profile_id || ''), String(r.status || ''), String(r.sent_at || '')];
    });
    var pending = all.filter(function (r) { return isPending_(r[1]); });

    writeSheet_(ss, 'ChoTiepNhan', pending, now);
    writeSheet_(ss, 'TatCa', all, now);
    return json_({ ok: true, total: all.length, pending: pending.length, sheetUrl: ss.getUrl() });
  } catch (err) {
    return json_({ ok: false, error: String(err.message || err) });
  } finally {
    try { lock.releaseLock(); } catch (x) {}
  }
}

function isPending_(status) {
  var t = String(status).normalize('NFC').toLowerCase();
  return t.indexOf('chờ') >= 0 && t.indexOf('tiếp nhận') >= 0;
}

function writeSheet_(ss, name, rows, now) {
  var sh = ss.getSheetByName(name) || ss.insertSheet(name);
  sh.clearContents();
  sh.getRange(1, 1, 1, HEADERS.length).setValues([HEADERS]).setFontWeight('bold');
  if (rows.length) {
    var data = rows.map(function (r, i) { return [i + 1, r[0], r[1], r[2], now]; });
    sh.getRange(2, 1, data.length, HEADERS.length).setValues(data);
  }
  sh.setFrozenRows(1);
}

function getSpreadsheet_() {
  var props = PropertiesService.getScriptProperties();
  var id = props.getProperty('SHEET_ID');
  if (id) {
    try { return SpreadsheetApp.openById(id); } catch (e) { /* bị xóa -> tạo lại */ }
  }
  var ss = SpreadsheetApp.create(SHEET_TITLE);
  props.setProperty('SHEET_ID', ss.getId());
  var first = ss.getSheets()[0];
  first.setName('ChoTiepNhan');
  return ss;
}

function safeEqual_(a, b) {
  if (a.length !== b.length) return false;
  var d = 0;
  for (var i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
