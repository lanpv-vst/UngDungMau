/* Thư viện làm việc với Oracle ADF của cổng DVC (chạy trong content script, dùng phiên đăng nhập của trình duyệt).
 * Dựng lại từ hotroDVC (DVCBackgroundWorker.check_data) và edvc_intake. */
(function (root) {
  'use strict';

  const ACTION = '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>action</s></k></m>';
  const VALUE_CHANGE = '<m xmlns="http://oracle.com/richClient/comm"><k v="autoSubmit"><b>1</b></k>' +
    '<k v="suppressMessageShow"><s>true</s></k><k v="type"><s>valueChange</s></k></m>';
  const EMPTY_RE = /Kh(?:&ocirc;|ô)ng c(?:&oacute;|ó) d(?:&#7919;|ữ) li(?:&#7879;|ệ)u/i;

  class NotLoggedIn extends Error {}

  /* ---------- tiện ích văn bản ---------- */
  function unescapeHtml(s) {
    return String(s == null ? '' : s)
      .replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16)))
      .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(parseInt(n, 10)))
      .replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"')
      .replace(/&#39;|&apos;/g, "'").replace(/&amp;/g, '&');
  }

  /** Phản hồi XML một phần của ADF -> HTML ghép từ các <![CDATA[...]]>; trang thường giữ nguyên. */
  function toHtml(text) {
    if (/<content\b/.test(text) || /Adf-Rich-Response-Type/.test(text)) {
      const out = [];
      const re = /<!\[CDATA\[([\s\S]*?)\]\]>/g;
      let m;
      while ((m = re.exec(text)) !== null) out.push(m[1]);
      return out.join('');
    }
    return text;
  }

  function ctrlStateIn(s) {
    const m = /_adf\.ctrl-state=([\w-]+)/.exec(s || '');
    return m ? m[1] : '';
  }

  function viewStateIn(text) {
    let m = /name=["']javax\.faces\.ViewState["'][^>]*value=["']([^"']+)["']/.exec(text);
    if (!m) m = /value=["']([^"']+)["'][^>]*name=["']javax\.faces\.ViewState["']/.exec(text);
    if (!m) m = /<update\b[^>]*id=["']javax\.faces\.ViewState["'][^>]*>\s*(?:<!\[CDATA\[)?([^<\]]+)/.exec(text);
    return m ? unescapeHtml(m[1]) : '';
  }

  /** Mô phỏng script "loopback" của ADF để tính địa chỉ tiếp theo (trình duyệt tự chạy JS, ta không chạy). */
  function loopbackUrl(url, text) {
    const m = /_addParam\(\s*query\s*,\s*["']_afrLoop["']\s*,\s*["'](\d+)["']/.exec(text);
    if (!m) return null;
    const em = /var\s+extraParams\s*=\s*\{([^}]*)\}/.exec(text);
    const extra = {};
    if (em) {
      const re = /['"]([^'"]+)['"]\s*:\s*['"]([^'"]*)['"]/g;
      let x;
      while ((x = re.exec(em[1])) !== null) extra[x[1]] = x[2];
    }
    const qi = url.indexOf('?');
    const base = qi < 0 ? url : url.slice(0, qi);
    const query = qi < 0 ? '' : url.slice(qi + 1).split('#')[0];
    const internal = new Set(['_afrLoop', '_afrWindowMode', '_afrWindowId', '_afrRedirect']);
    const pairs = [];
    for (const part of query.split('&')) {
      if (!part) continue;
      const i = part.indexOf('=');
      const k = i < 0 ? part : part.slice(0, i);
      let v = i < 0 ? '' : part.slice(i + 1);
      if (internal.has(k)) continue;
      if (Object.prototype.hasOwnProperty.call(extra, k)) { v = extra[k]; delete extra[k]; }
      pairs.push([k, v]);
    }
    pairs.push(['_afrLoop', m[1]], ['_afrWindowMode', '0'], ['_afrWindowId', 'null']);
    for (const k of Object.keys(extra)) pairs.push([k, extra[k]]);
    return base + '?' + pairs.map(([k, v]) => k + '=' + v).join('&');
  }

  function nextRedirect(url, text) {
    let m = /location\.replace\(["']([^"']+)/.exec(text);
    if (m) return new URL(unescapeHtml(m[1]), url).href;
    m = /<redirect>([\s\S]*?)<\/redirect>/.exec(text);
    if (m) return new URL(unescapeHtml(m[1].trim()), url).href;
    m = /<meta[^>]+http-equiv=["']refresh["'][^>]+content=["'][^"']*url=([^"']+)/i.exec(text);
    if (m) return new URL(unescapeHtml(m[1].trim()), url).href;
    return loopbackUrl(url, text);
  }

  function looksLoggedOut(url, text) {
    return /faces\/login/i.test(url) || /sf1:it1/i.test(text);
  }

  /* ---------- HTTP (dùng cookie của trình duyệt) ---------- */
  async function http(method, url, opts) {
    opts = opts || {};
    const init = { method, credentials: 'include', redirect: 'follow', headers: opts.headers || {} };
    if (opts.body != null) {
      init.body = opts.body;
      init.headers = Object.assign({ 'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8' }, init.headers);
    }
    let r;
    try { r = await fetch(url, init); }
    catch (e) { throw new Error('Không kết nối được ' + method + ' ' + String(url).replace(/(_adf\.ctrl-state=)[\w-]+/, '$1…').slice(0, 140) + ' (từ trang ' + (typeof location !== 'undefined' ? location.origin : '?') + ') — ' + e.message); }
    return { url: r.url, status: r.status, ecid: (r.headers && r.headers.get('Adf-Context-Id')) || '', text: await r.text() };
  }

  async function followAll(resp) {
    for (let i = 0; i < 8; i++) {
      const nxt = nextRedirect(resp.url, resp.text);
      if (!nxt) break;
      resp = await http('GET', nxt);
    }
    return resp;
  }

  function form(pairs) {
    const p = new URLSearchParams();
    for (const [k, v] of pairs) p.append(k, v);
    return p.toString();
  }

  /** Mở một "cửa sổ ADF" mới (ctrl-state riêng) để không làm hỏng trang người dùng đang xem. */
  async function newCtrlState(origin) {
    const r = await followAll(await http('GET', origin + '/backend/faces/Home'));
    if (looksLoggedOut(r.url, r.text)) throw new NotLoggedIn('Chưa đăng nhập DVC trên trình duyệt');
    const c = ctrlStateIn(r.url) || ctrlStateIn(r.text);
    if (!c) throw new Error('Không đọc được ctrl-state của DVC (url=' + r.url.slice(0, 120) + ')');
    return { ctrl: c, homeUrl: r.url };
  }

  async function fetchIntakePage(origin, ctrl) {
    const base = origin + '/backend/faces/GNHSTiepNhanHoSo?_adf.ctrl-state=' + ctrl;
    let r = await followAll(await http('GET', base));
    for (let i = 0; i < 5; i++) {
      if (looksLoggedOut(r.url, r.text)) throw new NotLoggedIn('Phiên DVC đã hết hạn');
      if (viewStateIn(r.text)) return { resp: r, base };
      const lp = /"_afrLoop"\s*,\s*"(\d+)"/.exec(r.text) || /_afrLoop=(\d+)/.exec(r.text);
      r = await followAll(await http('GET', base + (lp ? '&_afrLoop=' + lp[1] : '')));
    }
    throw new Error('Không đọc được màn Tiếp nhận hồ sơ (url=' + r.url.slice(0, 120) + ')');
  }

  /** Các input/select của form (bỏ nút bấm), dạng cặp [tên, giá trị]; select lấy mục đang chọn. */
  function formControls(html) {
    const doc = new DOMParser().parseFromString(html, 'text/html');
    const pairs = [];
    const selects = {};
    doc.querySelectorAll('input[name]').forEach((el) => {
      const name = el.getAttribute('name');
      const type = (el.getAttribute('type') || 'text').toLowerCase();
      if (name === 'javax.faces.ViewState' || name === 'org.apache.myfaces.trinidad.faces.FORM') return;
      if (['submit', 'button', 'image', 'file'].includes(type)) return;
      if ((type === 'checkbox' || type === 'radio') && !el.hasAttribute('checked')) return;
      pairs.push([name, el.getAttribute('value') || '']);
    });
    doc.querySelectorAll('select[name]').forEach((el) => {
      const name = el.getAttribute('name');
      const opts = Array.from(el.querySelectorAll('option')).map((o) => ({
        value: o.hasAttribute('value') ? o.getAttribute('value') : o.textContent.trim(),
        text: o.textContent.trim(),
        selected: o.hasAttribute('selected'),
      }));
      selects[name] = opts;
      const sel = opts.find((o) => o.selected) || opts[0];
      if (sel) pairs.push([name, sel.value]);
    });
    return { pairs, selects };
  }

  /* ---------- bảng hồ sơ (giống check_data) ---------- */
  function parseTable(html) {
    const doc = new DOMParser().parseFromString(html, 'text/html');
    let box = doc.getElementById('j_id__ctru4:r1:0:pc1:t7::db');
    if (!box) box = Array.from(doc.querySelectorAll('div[id]')).find((d) => /:pc1:t7::db$/.test(d.id)) || null;
    if (!box) return null;
    const table = box.querySelector('table');
    if (!table) return [];
    const rows = [];
    let adfIdx = 0;
    table.querySelectorAll('tr').forEach((tr) => {
      const cells = Array.from(tr.children).filter((c) => c.tagName === 'TD');
      if (cells.length < 4) return;
      const btn = cells[3].querySelector('button');
      const img = cells[3].querySelector('img');
      let status = '';
      if (btn && btn.getAttribute('title')) status = btn.getAttribute('title').trim();
      else if (img) status = (img.getAttribute('title') || img.getAttribute('alt') || '').trim();
      if (!status) return;
      const span = cells[0].querySelector('span');
      const stt = ((span ? span.textContent : cells[0].textContent) || '').trim();
      const sentAt = cells[1].textContent.trim();
      const maHoSo = cells[2].textContent.trim();
      let idx = adfIdx;
      const idEl = tr.querySelector('[id*=":pc1:t7:"]');
      const im = idEl ? /:pc1:t7:(\d+):/.exec(idEl.id) : null;
      if (im) idx = parseInt(im[1], 10);
      adfIdx += 1;
      if (maHoSo.length > 3) rows.push({ stt, sent_at: sentAt, profile_id: maHoSo, status, index: idx });
    });
    return rows;
  }

  /** Đọc đủ danh sách hồ sơ ở màn Tiếp nhận (chọn hiển thị 1000 dòng). */
  async function listIntake(origin) {
    const { ctrl } = await newCtrlState(origin);
    let { resp, base } = await fetchIntakePage(origin, ctrl);
    const html0 = toHtml(resp.text);
    const { pairs, selects } = formControls(html0);
    const selName = Object.keys(selects).find((n) => /:soc5$/.test(n));
    if (!selName) throw new Error('Không tìm thấy ô chọn số dòng hiển thị (soc5)');
    const opts = selects[selName];
    const opt = opts.find((o) => o.text === '1000' || o.value === '1000') || opts[opts.length - 1];
    const prefix = selName.replace(/:soc5$/, '');
    const ca = /<content\b[^>]*\baction="([^"]*)"/.exec(resp.text);
    const formEl = /<form\b[^>]*\baction=["']([^"']*)["']/i.exec(html0);
    const action = ca ? ca[1] : (formEl ? formEl[1] : '');
    const postUrl = new URL(unescapeHtml(action), resp.url).href;
    const viewState = viewStateIn(resp.text);
    const body = pairs.filter(([k]) => k !== selName).concat([
      [selName, opt.value],
      ['org.apache.myfaces.trinidad.faces.FORM', 'f1'],
      ['javax.faces.ViewState', viewState],
      ['oracle.adf.view.rich.RENDER', ACTION],
      ['oracle.adf.view.rich.DELTAS', '{' + prefix + ':pc1:t7={viewportSize=26}}'],
      ['event', selName],
      ['event.' + selName, VALUE_CHANGE],
      ['oracle.adf.view.rich.PROCESS', selName],
    ]);
    await http('POST', postUrl, { body: form(body), headers: { 'Adf-Rich-Message': 'true', 'Adf-Ads-Page-Id': '2', Accept: '*/*' } });

    for (let attempt = 0; attempt < 4; attempt++) {
      const page = await fetchIntakePage(origin, ctrl);
      const html = toHtml(page.resp.text);
      const rows = parseTable(html);
      if (rows && rows.length) return { rows, ctrl, prefix, viewState: viewStateIn(page.resp.text), pageUrl: page.resp.url };
      if (EMPTY_RE.test(page.resp.text) || (rows && rows.length === 0 && attempt >= 1)) return { rows: [], ctrl, prefix, viewState: viewStateIn(page.resp.text), pageUrl: page.resp.url };
      await new Promise((r) => setTimeout(r, 500));
    }
    throw new Error('Không tải được danh sách hồ sơ');
  }

  /** Tiếp nhận một hồ sơ (như tự động tiếp nhận của bản gốc): chọn dòng rồi bấm "Tiếp nhận". */
  async function acceptProfile(origin, ctx, row) {
    const root = ctx.prefix.replace(/:0$/, '');
    const hdr = { 'Adf-Rich-Message': 'true', Accept: '*/*' };
    const clickId = ctx.prefix + ':pc1:t7:' + row.index + ':j_id__ctru574pc2';
    let vs = ctx.viewState;
    let r = await http('POST', ctx.pageUrl, {
      headers: hdr,
      body: form([
        ['oracle.adf.view.rich.PROCESS', ctx.prefix + ':pc1'],
        ['event.' + clickId, ACTION], ['event', clickId],
        ['javax.faces.ViewState', vs], ['org.apache.myfaces.trinidad.faces.FORM', 'f1'],
      ]),
    });
    vs = viewStateIn(r.text) || vs;
    await new Promise((res) => setTimeout(res, 200));
    const btn = ctx.prefix + ':cbTiepNhanUp';
    r = await http('POST', ctx.pageUrl, {
      headers: hdr,
      body: form([
        ['oracle.adf.view.rich.PROCESS', root],
        ['event.' + btn, ACTION], ['event', btn],
        ['javax.faces.ViewState', vs], ['org.apache.myfaces.trinidad.faces.FORM', 'f1'],
      ]),
    });
    ctx.viewState = viewStateIn(r.text) || vs;
    return /thành công/i.test(r.text);
  }

  /* ---------- giờ làm việc (trừ thứ 7, chủ nhật) ---------- */
  function workHours(start, end) {
    let total = 0;
    let cur = new Date(start.getTime());
    const midnightNext = (d) => new Date(d.getFullYear(), d.getMonth(), d.getDate() + 1, 0, 0, 0, 0);
    const sameOrAfterDay = (a, b) => new Date(a.getFullYear(), a.getMonth(), a.getDate()) < new Date(b.getFullYear(), b.getMonth(), b.getDate());
    const weekday = (d) => (d.getDay() + 6) % 7; // 0 = thứ 2
    while (sameOrAfterDay(cur, end)) {
      const nxt = midnightNext(cur);
      if (weekday(cur) < 5) total += nxt - cur;
      cur = nxt;
    }
    if (weekday(cur) < 5) total += Math.max(0, end - cur);
    return total / 3600000;
  }

  function parseVnDateTime(s) {
    const m = /(\d{2})\/(\d{2})\/(\d{4})\s+(\d{2}):(\d{2})/.exec(s || '');
    return m ? new Date(+m[3], +m[2] - 1, +m[1], +m[4], +m[5]) : null;
  }

  /** Thống kê + cảnh báo như check_data của bản gốc. */
  function analyze(rows, settings, now) {
    now = now || new Date();
    const stats = { 'Chờ CBKT/KSC tiếp nhận hồ sơ': 0, 'CBKT/KSC đã tiếp nhận hồ sơ': 0, 'Chờ TPKT/TPKSC kiểm soát hồ sơ': 0 };
    const sapHetHanTiepNhan = [];
    const sapHetHanXuLy = [];
    const gap = [];
    for (const r of rows) {
      const st = r.status;
      const t = parseVnDateTime(r.sent_at);
      if (st.includes('Chờ') && st.includes('tiếp nhận hồ sơ')) {
        stats['Chờ CBKT/KSC tiếp nhận hồ sơ']++;
        if (t) {
          const h = workHours(t, now);
          if (h >= settings.canhBaoTiepNhanH) sapHetHanTiepNhan.push(Object.assign({ gio: h }, r));
          if (h >= settings.autoTiepNhanH) gap.push(r);
        }
      }
      if (st.includes('đã tiếp nhận hồ sơ')) {
        stats['CBKT/KSC đã tiếp nhận hồ sơ']++;
        if (t && workHours(t, now) >= 43) sapHetHanXuLy.push(Object.assign({ gio: workHours(t, now) }, r));
      }
      if (st.includes('kiểm soát hồ sơ')) stats['Chờ TPKT/TPKSC kiểm soát hồ sơ']++;
    }
    return { total: rows.length, stats, sapHetHanTiepNhan, sapHetHanXuLy, gap };
  }

  const api = {
    NotLoggedIn, toHtml, unescapeHtml, ctrlStateIn, viewStateIn, loopbackUrl, nextRedirect,
    parseTable, formControls, http, followAll, form, newCtrlState, looksLoggedOut, workHours, parseVnDateTime, analyze, listIntake, acceptProfile,
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.DvcAdf = api;
})(typeof self !== 'undefined' ? self : this);
