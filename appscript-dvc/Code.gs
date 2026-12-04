/**
 * Web app Apps Script: đăng nhập cổng DVC (Oracle ADF) và lấy danh sách hồ sơ
 * ở màn "Giao nhận hồ sơ trực tuyến / Tiếp nhận" (GNHSTiepNhanHoSo).
 * Port từ edvc_intake.py (bản decompile). Mật khẩu KHÔNG được lưu, chỉ dùng trong 1 lần gọi.
 */
var BASE = 'https://dvc.vst.gov.vn';
var UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36';
var ACTION = '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>action</s></k></m>';

function doGet() {
  return HtmlService.createHtmlOutputFromFile('Index').setTitle('Hồ sơ chờ tiếp nhận DVC');
}

/** Gọi từ giao diện. Trả {ok, rows[], error}. */
function getPendingProfiles(username, password) {
  try {
    if (!username || !password) throw new Error('Nhập tài khoản và mật khẩu');
    var s = new AdfSession_(BASE);
    s.login(username, password);
    var rows = s.listProfiles();
    return { ok: true, total: rows.length, rows: rows };
  } catch (e) {
    return { ok: false, error: String(e.message || e) };
  }
}

/* ---------------- Phiên HTTP có cookie + redirect thủ công ---------------- */
function AdfSession_(base) {
  this.base = base;
  this.jar = {};
  this.lastUrl = '';
  this.ctrl = '';
  this.homeRef = '';
}

AdfSession_.prototype.cookieHeader_ = function () {
  var j = this.jar;
  return Object.keys(j).map(function (k) { return k + '=' + j[k]; }).join('; ');
};

AdfSession_.prototype.saveCookies_ = function (resp) {
  var h = resp.getAllHeaders();
  var sc = h['Set-Cookie'] || h['set-cookie'];
  if (!sc) return;
  var list = Array.isArray(sc) ? sc : [sc];
  for (var i = 0; i < list.length; i++) {
    var kv = String(list[i]).split(';')[0];
    var p = kv.indexOf('=');
    if (p > 0) this.jar[kv.substring(0, p).trim()] = kv.substring(p + 1).trim();
  }
};

/** opts: {method, payload(string urlencoded), headers}. Tự theo redirect, trả {text, url, code}. */
AdfSession_.prototype.fetch_ = function (url, opts) {
  opts = opts || {};
  var method = opts.method || 'get';
  var payload = opts.payload;
  for (var hop = 0; hop < 10; hop++) {
    var headers = { 'User-Agent': UA, 'Accept-Language': 'vi-VN,vi;q=0.9' };
    var ck = this.cookieHeader_();
    if (ck) headers['Cookie'] = ck;
    for (var k in (opts.headers || {})) headers[k] = opts.headers[k];
    var req = { method: method, headers: headers, followRedirects: false, muteHttpExceptions: true };
    if (payload != null && method === 'post') {
      req.payload = payload;
      req.contentType = 'application/x-www-form-urlencoded; charset=UTF-8';
    }
    var resp = UrlFetchApp.fetch(url, req);
    this.saveCookies_(resp);
    var code = resp.getResponseCode();
    if (code >= 300 && code < 400) {
      var loc = resp.getHeaders()['Location'] || resp.getHeaders()['location'];
      if (!loc) throw new Error('Redirect không có Location (' + code + ')');
      url = this.abs_(loc, url);
      method = 'get'; payload = null; opts.headers = opts.headers || {};
      continue;
    }
    this.lastUrl = url;
    return { text: resp.getContentText('UTF-8'), url: url, code: code };
  }
  throw new Error('Quá nhiều lần redirect');
};

AdfSession_.prototype.abs_ = function (loc, from) {
  if (/^https?:\/\//i.test(loc)) return loc;
  var m = from.match(/^(https?:\/\/[^\/]+)(\/.*)?$/);
  if (loc.charAt(0) === '/') return m[1] + loc;
  var dir = (m[2] || '/').replace(/[^\/]*$/, '');
  return m[1] + dir + loc;
};

function form_(pairs) {
  return pairs.map(function (p) { return encodeURIComponent(p[0]) + '=' + encodeURIComponent(p[1]); }).join('&');
}

/* ---------------- Đăng nhập ---------------- */
AdfSession_.prototype.login = function (user, pass) {
  var r = this.fetch_(this.base + '/backend/faces/login');
  var m = r.text.match(/location\.replace\("([^"]+)"\)/);
  if (m) r = this.fetch_(this.abs_(m[1], r.url));
  var c = r.url.match(/_adf\.ctrl-state=([\w-]+)/);
  if (!c) throw new Error('Không đọc được ctrl-state trang login');
  var loginCtrl = c[1];
  var scan = scanPage_(r.text);
  if (!scan.viewstate) throw new Error('Không đọc được ViewState trang login');

  var body = form_([
    ['r1:0:pt1:sf1:it1', user],
    ['r1:0:pt1:sf1:it2', pass],
    ['org.apache.myfaces.trinidad.faces.FORM', 'f1'],
    ['javax.faces.ViewState', scan.viewstate],
    ['event', 'r1:0:pt1:sf1:cbLogin'],
    ['event.r1:0:pt1:sf1:cbLogin', ACTION],
    ['oracle.adf.view.rich.PROCESS', 'r1']
  ]);
  var res = this.fetch_(this.base + '/backend/faces/Home?_adf.ctrl-state=' + loginCtrl,
    { method: 'post', payload: body, headers: { 'Referer': r.url, 'Adf-Ads-Page-Id': '1' } });
  if (/faces\/login/i.test(res.url) || res.text.toLowerCase().indexOf('sf1:it1') >= 0) {
    throw new Error('Đăng nhập thất bại (sai tài khoản/mật khẩu?)');
  }
  var loc = res.text.match(/location\.replace\("([^"]+)"\)/);
  if (loc) res = this.fetch_(this.abs_(loc[1], res.url));
  this.homeRef = res.url;
  var c2 = res.url.match(/_adf\.ctrl-state=([\w-]+)/);
  this.ctrl = c2 ? c2[1] : loginCtrl;
};

/* ---------------- Mở màn tiếp nhận + lấy danh sách ---------------- */
AdfSession_.prototype.fetchIntake_ = function () {
  var base = this.base + '/backend/faces/GNHSTiepNhanHoSo?_adf.ctrl-state=' + this.ctrl;
  var hdr = { 'Referer': this.homeRef };
  var r = this.fetch_(base, { headers: hdr });
  for (var i = 0; i < 5; i++) {
    if (/faces\/login/i.test(r.url)) throw new Error('Phiên hết hạn / bị đưa về trang đăng nhập');
    var sc = scanPage_(r.text);
    if (sc.viewstate && sc.forms.length) return { r: r, scan: sc };
    var lp = r.text.match(/"_afrLoop"\s*,\s*"(\d+)"/) || r.text.match(/_afrLoop=(\d+)/);
    if (!lp) Utilities.sleep(400);
    r = this.fetch_(base + (lp ? '&_afrLoop=' + lp[1] : ''), { headers: hdr });
  }
  throw new Error('Không đọc được form ADF màn tiếp nhận');
};

AdfSession_.prototype.listProfiles = function () {
  var pg = this.fetchIntake_();
  var scan = pg.scan;

  // select số dòng/trang (tên kết thúc :soc5) -> chọn 1000
  var selName = null, opt = null;
  Object.keys(scan.selects).forEach(function (n) {
    if (/:soc5$/.test(n)) selName = n;
  });
  if (!selName) throw new Error('Không tìm thấy lựa chọn số dòng hiển thị (soc5)');
  var opts = scan.selects[selName];
  opt = opts.filter(function (o) { return o.value === '1000' || o.text.indexOf('1000') >= 0; })[0] || opts[opts.length - 1];
  var prefix = selName.replace(/:soc5$/, '');

  var postUrl = this.abs_(unescapeHtml_(scan.forms[0].action || ''), pg.r.url);
  var pairs = scan.inputs.filter(function (p) { return p[0] !== selName; });
  pairs.push([selName, opt.value]);
  pairs.push(['org.apache.myfaces.trinidad.faces.FORM', scan.forms[0].id || 'f1']);
  pairs.push(['javax.faces.ViewState', scan.viewstate]);
  pairs.push(['oracle.adf.view.rich.RENDER', ACTION]);
  pairs.push(['oracle.adf.view.rich.DELTAS', '{' + prefix + ':pc1:t7={viewportSize=26}}']);
  var payload = '<m xmlns="http://oracle.com/richClient/comm"><k v="autoSubmit"><b>1</b></k>' +
    '<k v="suppressMessageShow"><s>true</s></k><k v="type"><s>valueChange</s></k></m>';
  pairs.push(['event', selName]);
  pairs.push(['event.' + selName, payload]);
  pairs.push(['oracle.adf.view.rich.PROCESS', selName]);

  this.fetch_(postUrl, { method: 'post', payload: form_(pairs), headers: {
    'Referer': pg.r.url, 'Accept': '*/*', 'Adf-Ads-Page-Id': '2', 'Adf-Rich-Message': 'true', 'Origin': this.base } });

  // đọc lại trang để có danh sách đầy đủ
  for (var a = 0; a < 4; a++) {
    var pg2 = this.fetchIntake_();
    var rows = parseProfiles_(pg2.r.text);
    if (rows.length || /['"]rows['"]\s*:\s*1000/.test(pg2.r.text)) return rows;
    Utilities.sleep(400);
  }
  throw new Error('Không tải được danh sách hồ sơ');
};

/* ---------------- Parse HTML ---------------- */
function parseProfiles_(raw) {
  var rows = [];
  var re = /<tr\b([^>]*)>([\s\S]*?)<\/tr>/gi, tr;
  while ((tr = re.exec(raw)) !== null) {
    var body = tr[2];
    var pm = body.match(/H\d{2}_\d{7}_\d{10}/);
    var em = body.match(/\bid=["']([^"']*:pc1:t7:(\d+):j_id__ctru578pc2)["']/i);
    if (!pm || !em) continue;
    var idx = parseInt(em[2], 10);
    var st = raw.match(new RegExp('\\bid=["\'][^"\']*:pc1:t7:' + idx + ':cb51["\'][^>]*(?:title|alt)=["\']([^"\']+)', 'i'));
    var dt = unescapeHtml_(body).match(/\d{2}\/\d{2}\/\d{4}\s+\d{2}:\d{2}/);
    rows.push({ index: idx, profile_id: pm[0], status: st ? unescapeHtml_(st[1]).trim() : '', sent_at: dt ? dt[0] : '' });
  }
  rows.sort(function (a, b) { return a.index - b.index; });
  return rows;
}

function scanPage_(html) {
  var out = { forms: [], inputs: [], selects: {}, viewstate: '' };
  var skip = { submit: 1, button: 1, image: 1, file: 1 };
  (html.match(/<form\b[^>]*>/gi) || []).forEach(function (t) { out.forms.push(attrs_(t)); });
  (html.match(/<input\b[^>]*>/gi) || []).forEach(function (t) {
    var a = attrs_(t); if (!a.name) return;
    if (a.name === 'javax.faces.ViewState') { out.viewstate = unescapeHtml_(a.value || ''); return; }
    if (a.name === 'org.apache.myfaces.trinidad.faces.FORM') return;
    var type = (a.type || 'text').toLowerCase();
    if (skip[type]) return;
    if ((type === 'checkbox' || type === 'radio') && !('checked' in a)) return;
    out.inputs.push([a.name, unescapeHtml_(a.value || '')]);
  });
  var sre = /<select\b([^>]*)>([\s\S]*?)<\/select>/gi, sm;
  while ((sm = sre.exec(html)) !== null) {
    var sa = attrs_('<select ' + sm[1] + '>'); if (!sa.name) continue;
    var list = [], ore = /<option\b([^>]*)>([\s\S]*?)<\/option>/gi, om;
    while ((om = ore.exec(sm[2])) !== null) {
      var oa = attrs_('<option ' + om[1] + '>');
      var text = unescapeHtml_(om[2].replace(/<[^>]+>/g, '')).trim();
      list.push({ value: oa.value != null ? unescapeHtml_(oa.value) : text, text: text, selected: 'selected' in oa });
    }
    out.selects[sa.name] = list;
    var sel = list.filter(function (o) { return o.selected; })[0] || list[0];
    if (sel) out.inputs.push([sa.name, sel.value]);
  }
  return out;
}

function attrs_(tag) {
  var a = {}, re = /([\w:.-]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g, m;
  tag = tag.replace(/^<\w+/, '').replace(/\/?>$/, '');
  while ((m = re.exec(tag)) !== null) a[m[1].toLowerCase()] = m[2] != null ? m[2] : (m[3] != null ? m[3] : (m[4] != null ? m[4] : ''));
  return a;
}

function unescapeHtml_(s) {
  return String(s).replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&#(\d+);/g, function (_, n) { return String.fromCharCode(n); });
}
