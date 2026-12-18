/* Máy khách iDVC: tìm hồ sơ theo "Ngày KBNN hoàn thành", mở chi tiết, bấm In từng chứng từ, đọc GRDT/UNC.
 * Dựng lại từ edvc_requests.py (DvcRequestsClient). Chạy trong content script, dùng phiên đăng nhập của trình duyệt. */
(function (root) {
  'use strict';
  const Adf = root.DvcAdf || (typeof require !== 'undefined' ? require('./adf.js') : null);
  const Parser = root.DvcParser || (typeof require !== 'undefined' ? require('./parser.js') : null);

  const ACTION = '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>action</s></k></m>';
  const RETURN = '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>return</s></k></m>';
  const P = 'pt1:r1:0:';
  const FORM_BASE = [
    ['it7', ''], ['smc2', '6'], ['it17', ''], ['soc4', '0'], ['it2', ''], ['it1', ''], ['id6', ''], ['id1', ''], ['id7', ''],
    ['id2', ''], ['id4', ''], ['id3', ''], ['j_id__ctru73pc2', ''], ['j_id__ctru76pc2', ''], ['it3', ''], ['it5', ''], ['it4', ''],
    ['it6', ''], ['j_id__ctru94pc2', ''], ['soc6', '0'], ['j_id__ctru106pc2', ''], ['soc2', ''], ['soc5', ''], ['soc55', '0'],
    ['soc85', '1'], ['smc1', '0'], ['smc1', '1'], ['smc1', '2'], ['smc1', '3'], ['j_id__ctru213pc2', '1'], ['soc3', '2'],
  ].map(([k, v]) => [P + k, v]);
  const MAHS = /H\d{2}_\d{7}_\w+/;
  const DATETIME = /\d{2}\/\d{2}\/\d{4}(?:\s+\d{2}:\d{2})?/g;
  const STATUS_LABEL = 'Đã được LĐ KBNN phê duyệt';
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  class Stopped extends Error {}

  const fragments = (xml) => Array.from(xml.matchAll(/<!\[CDATA\[([\s\S]*?)\]\]>/g)).map((m) => m[1]).join('');

  /** 'yyyy-mm-dd' (ô chọn ngày của trình duyệt) -> 'dd/mm/yyyy' */
  function vnDate(iso) {
    const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || '');
    return m ? m[3] + '/' + m[2] + '/' + m[1] : iso;
  }

  /** Số dòng hiển thị 'Tổng số bản ghi : N' */
  function totalRecords(xml) {
    const m = /b(?:&#7843;|ả|a)n ghi[\s\S]{0,300}?[:>]\s*([\d.,]+)</.exec(xml);
    if (!m) return null;
    const n = parseInt(m[1].replace(/[.,]/g, ''), 10);
    return isNaN(n) ? null : n;
  }

  /** [{idx, maHoSo, ngayGui}] từ XML kết quả tìm kiếm. Ngày của dòng N = ngày gần nhất đứng TRƯỚC link mã hồ sơ N. */
  function parseResultRows(xml) {
    const seen = new Set(), anchors = [];
    const re = /pc1:t1:(\d+):ot1/g;
    let m;
    while ((m = re.exec(xml))) { const i = +m[1]; if (!seen.has(i)) { seen.add(i); anchors.push([i, m.index]); } }
    const rows = [];
    for (const [idx, pos] of anchors) {
      const mh = MAHS.exec(xml.slice(pos, pos + 300));
      let dt = '';
      const win = xml.slice(Math.max(0, pos - 4000), pos);
      let d;
      DATETIME.lastIndex = 0;
      while ((d = DATETIME.exec(win))) dt = d[0];
      if (mh) rows.push({ idx, maHoSo: mh[0], ngayGui: dt.trim() });
    }
    return rows.sort((a, b) => a.idx - b.idx);
  }

  /** Đọc bảng chứng từ + file đính kèm ở màn chi tiết hồ sơ. */
  function parseDetail(html) {
    const doc = new DOMParser().parseFromString(html, 'text/html');
    const byId = (id) => doc.getElementById(id);
    const tableLoaded = !!byId('pt1:r1:1:pc3:t1') || /pt1:r1:1:pc3:t1:\d+:cl8/.test(html);
    const rows = [];
    for (let i = 0; i < 200; i++) {
      const a = byId('pt1:r1:1:pc3:t1:' + i + ':cl8');
      if (!a && !byId('pt1:r1:1:pc3:t1:' + i + ':cl10')) break;
      const typeEl = byId('pt1:r1:1:pc3:t1:' + i + ':cl10'), stEl = byId('pt1:r1:1:pc3:t1:' + i + ':cl12');
      const typeText = typeEl ? typeEl.textContent.replace(/\s+/g, ' ').trim() : '';
      const t = typeText.toLowerCase();
      let docType = 'SKIP';
      if (Parser.isExcludedDocumentName(typeText)) docType = 'SKIP';
      else if (t.indexOf('giấy rút') >= 0) docType = 'GRDT';
      else if (t.indexOf('ủy nhiệm') >= 0 || t.indexOf('uỷ nhiệm') >= 0) docType = 'UNC';
      else if (t.indexOf('đề nghị') >= 0 || t.indexOf('tạm ứng') >= 0) docType = 'TTTU';
      rows.push({
        index: i, number: a ? a.textContent.trim() : '', typeText, docType,
        status: stEl ? stEl.textContent.replace(/\s+/g, ' ').trim() : '',
        hasPrint: !!byId('pt1:r1:1:pc3:t1:' + i + ':cb12'),
        excluded: Parser.isExcludedDocumentName(typeText),
      });
    }
    const attachments = [];
    doc.querySelectorAll('input[name*="gnTl:"][name$=":dc_it2"]').forEach((el) => attachments.push([el.name, el.value || '']));
    return { tableLoaded, rows, rowCount: rows.length, attachments };
  }

  class IdvcClient {
    constructor(opts) {
      this.origin = (opts && opts.origin) || location.origin;
      this.log = (opts && opts.log) || (() => {});
      this.stopped = false;
      this.statusValue = '6';
      this.viewState = '';
      this.ecid = '';
      this.searchUrl = '';
      this.referer = '';
      this.formPairs = FORM_BASE.slice();
      this.page = 1;
      this.pageSize = 25;
    }
    stop() { this.stopped = true; }
    check() { if (this.stopped) throw new Stopped('Đã dừng theo yêu cầu'); }

    static setPair(pairs, key, value) {
      const i = pairs.findIndex((p) => p[0] === key);
      if (i >= 0) pairs[i] = [key, value]; else pairs.push([key, value]);
    }

    static headers() { return { 'Adf-Rich-Message': 'true', 'Adf-Ads-Page-Id': '2', Accept: '*/*' }; }

    async openSearch() {
      const { ctrl } = await Adf.newCtrlState(this.origin);
      const base = this.origin + '/backend/faces/YCTTTimKiemDonGian';
      let r = await Adf.followAll(await Adf.http('GET', base + '?_adf.ctrl-state=' + ctrl, { headers: IdvcClient.headers() }));
      for (let i = 0; i < 4 && !Adf.viewStateIn(r.text); i++) {
        if (Adf.looksLoggedOut(r.url, r.text)) throw new Adf.NotLoggedIn('Phiên DVC đã hết hạn');
        const lp = /"_afrLoop"\s*,\s*"(\d+)"/.exec(r.text) || /_afrLoop=(\d+)/.exec(r.text);
        r = await Adf.followAll(await Adf.http('GET', r.url + (lp && r.url.indexOf('_afrLoop') < 0 ? '&_afrLoop=' + lp[1] + '&_afrWindowMode=0&_afrWindowId=null' : ''), { headers: IdvcClient.headers() }));
      }
      this.viewState = Adf.viewStateIn(r.text);
      if (!this.viewState) throw new Error('Không đọc được trang Tìm kiếm hồ sơ (iDVC). Tài khoản có quyền màn này không?');
      this.referer = r.url;
      const cs = Array.from(r.text.matchAll(/_adf\.ctrl-state=([\w-]+)/g));
      const c = cs.length ? cs[cs.length - 1][1] : ctrl;
      this.searchUrl = base + '?_adf.ctrl-state=' + c;
      const html = Adf.toHtml(r.text);
      const m = Array.from(html.matchAll(/name=["']pt1:r1:0:smc2["']\s+value=["']([^"']*)["']\s+_adfTrueVal=["']([^"']*)["']/g))
        .find((x) => Parser.unescapeHtml(x[2]).trim().toLowerCase() === STATUS_LABEL.toLowerCase());
      if (m) { if (m[1] !== this.statusValue) this.log('Trạng thái "' + STATUS_LABEL + '" = giá trị ' + m[1] + ' (theo vai trò tài khoản)'); this.statusValue = m[1]; }
      else this.log('Không dò được giá trị trạng thái "' + STATUS_LABEL + '", dùng mặc định ' + this.statusValue);
      return true;
    }

    /** POST một sự kiện ADF; trả về nội dung trả lời (XML). */
    async postEvent(pairs, eventId, o) {
      o = o || {};
      const data = pairs.slice();
      data.push(['org.apache.myfaces.trinidad.faces.FORM', 'f1'], ['javax.faces.ViewState', this.viewState || '']);
      if (o.render) data.push(['oracle.adf.view.rich.RENDER', o.render]);
      if (o.deltas) data.push(['oracle.adf.view.rich.DELTAS', o.deltas]);
      data.push(['event', eventId], ['event.' + eventId, o.payload || ACTION], ['oracle.adf.view.rich.PROCESS', o.process || 'pt1:r1']);
      if (o.extra) data.push.apply(data, o.extra);
      const r = await Adf.http('POST', this.searchUrl, { body: Adf.form(data), headers: Object.assign(IdvcClient.headers(), { Referer: this.referer }) });
      if (r.status >= 400) throw new Error('DVC trả lỗi HTTP ' + r.status);
      if (r.ecid) this.ecid = r.ecid;
      const vs = Adf.viewStateIn(r.text);
      if (vs) this.viewState = vs;
      return r.text;
    }

    /** Tìm theo ngày KBNN hoàn thành (dd/mm/yyyy hoặc yyyy-mm-dd). */
    async search(fromDate, toDate) {
      this.check();
      const panel = FORM_BASE.slice();
      IdvcClient.setPair(panel, P + 'smc2', this.statusValue);
      await this.postEvent(panel, P + 'cb3');
      const pairs = FORM_BASE.slice();
      IdvcClient.setPair(pairs, P + 'smc2', this.statusValue);
      IdvcClient.setPair(pairs, P + 'id4', vnDate(fromDate));
      IdvcClient.setPair(pairs, P + 'id3', vnDate(toDate));
      IdvcClient.setPair(pairs, P + 'j_id__ctru213pc2', '1');
      this.page = 1;
      const xml = await this.postEvent(pairs, P + 'cb4');
      this.formPairs = pairs;
      this.lastXml = xml;
      this.total = totalRecords(xml);
      return parseResultRows(xml);
    }

    async goToPage(n) {
      this.check();
      const field = P + 'j_id__ctru213pc2';
      const pairs = this.formPairs.slice();
      IdvcClient.setPair(pairs, field, String(n));
      const payload = '<m xmlns="http://oracle.com/richClient/comm"><k v="_custom"><b>1</b></k><k v="fvalue"><s>' + n + '</s></k><k v="type"><s>EnterEvent</s></k></m>';
      const xml = await this.postEvent(pairs, field, { payload, process: field, deltas: '{pt1:r1:0:pc1:t1={viewportSize=26,rows=25}}' });
      this.page = n; this.formPairs = pairs; this.lastXml = xml;
      return parseResultRows(xml);
    }

    async fetchStream() {
      const vs = encodeURIComponent(this.viewState || '');
      const url = this.searchUrl + '&Adf-Rich-Message=true&unique=' + Date.now() + (this.ecid ? '&_afrECID=' + encodeURIComponent(this.ecid) : '') +
        '&oracle.adf.view.rich.STREAM=pt1:r1:1:pc1:gnTl,pt1:r1:1:pc3:t1,pt1:r1:1:pc4:t3&javax.faces.ViewState=' + vs;
      const r = await Adf.http('GET', url, { headers: Object.assign(IdvcClient.headers(), { 'Cache-Control': 'no-cache', Referer: this.referer }) });
      return r.text;
    }

    /** Mở chi tiết hồ sơ ở dòng rowIdx; trả về { html, detail }. */
    async openDetail(rowIdx, totalRows, expectMaHoSo) {
      this.check();
      const deltas = '{pt1:r1:0:pc1:t1={viewportSize=' + (totalRows + 1) + ',rows=' + totalRows + ',selectedRowKeys=' + rowIdx + '}}';
      const xml = await this.postEvent(this.formPairs, P + 'pc1:t1:' + rowIdx + ':ot1', { render: 'pt1:r1', deltas, process: P + 'pc1' });
      const main = fragments(xml);
      let last = '';
      for (let attempt = 0; attempt < 4; attempt++) {
        this.check();
        const supp = fragments(await this.fetchStream());
        const html = main + supp;
        const detail = parseDetail(html);
        if (!detail.tableLoaded) { last = 'Bảng chứng từ chưa tải xong'; await sleep(500); continue; }
        const codes = html.match(/H\d{2}_\d{7}_\w+/g) || [];
        if (expectMaHoSo && codes.length && codes.indexOf(expectMaHoSo) < 0) { last = 'Response chi tiết không khớp hồ sơ ' + expectMaHoSo; await sleep(400); continue; }
        this.detailAttachments = detail.attachments;
        return { html, detail };
      }
      throw new Error(last || 'Không mở được chi tiết hồ sơ ' + expectMaHoSo);
    }

    /** Bấm In ở chứng từ ctIdx; trả về { dialogUrl, popupId }. */
    async clickPrint(ctIdx, ctRows, first) {
      this.check();
      const n = ctRows + 1;
      const deltas = first ? '{pt1:r1:1:pc1:gnTl={viewportSize=' + n + '},pt1:r1:1:pc3:t1={viewportSize=' + n + '},pt1:r1:1:pc4:t3={viewportSize=' + n + '}}' : null;
      const ev = 'pt1:r1:1:pc3:t1:' + ctIdx + ':cb12';
      const xml = await this.postEvent(this.detailAttachments || [], ev, { deltas, process: 'pt1:r1:1:pc3' });
      const dm = /_dialogURL['"]\s*:\s*['"]([^'"]+)['"]/.exec(xml) || /<redirect>([\s\S]*?)<\/redirect>/.exec(xml);
      if (!dm) throw new Error('Không mở được popup In');
      const pm = /AdfRichPopup\('(\w+)'/.exec(xml);
      return { dialogUrl: new URL(Parser.unescapeHtml(dm[1].trim()).replace(/\\u0026/g, '&').replace(/\\\//g, '/'), this.origin).href, popupId: pm ? pm[1] : null, eventId: ev };
    }

    async fetchDialogHtml(dialogUrl) {
      let url = dialogUrl, text = '';
      for (let i = 0; i < 5; i++) {
        const r = await Adf.http('GET', url, { headers: IdvcClient.headers() });
        text = r.text;
        if (/JRCEL|GIẤY RÚT DỰ TOÁN|GIẤY RÚT VỐN|GIẤY ĐỀ NGHỊ THANH TOÁN VỐN|ỦY NHIỆM CHI|MÃ SỐ HỒ SƠ/i.test(Adf.toHtml(text))) return Adf.toHtml(text);
        const redir = /<redirect>([\s\S]*?)<\/redirect>/.exec(text);
        if (redir) { url = new URL(Parser.unescapeHtml(redir[1].trim()), r.url).href; continue; }
        const lp = /_afrLoop=(\d+)/.exec(text) || /"_afrLoop"\s*,\s*"(\d+)"/.exec(text);
        if (lp && url.indexOf('_afrLoop') < 0) { url += '&_afrLoop=' + lp[1] + '&_afrWindowMode=1&_afrWindowId=null'; continue; }
        await sleep(300);
      }
      return Adf.toHtml(text);
    }

    async closePrintPopup(ctx) {
      try {
        await this.postEvent(this.detailAttachments || [], ctx.eventId, { payload: RETURN, process: ctx.eventId });
        await this.postEvent([], 'afr::DlgSrvPopupCtnr', { payload: '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>popupRemove</s></k></m>', process: 'afr::DlgSrvPopupCtnr' });
      } catch (e) { /* đóng không được cũng không sao */ }
    }

    async closeDetail() {
      await this.postEvent(this.detailAttachments || [], 'pt1:r1:1:cb10', { render: 'pt1:r1', process: 'pt1:r1' });
      if (this.page > 1) { const p = this.page; this.page = 1; await this.goToPage(p); }
    }
  }

  /** Chạy trọn quy trình: duyệt các trang, mở từng hồ sơ, đọc từng chứng từ "Đã thanh toán". */
  async function sync(client, from, to, opts) {
    opts = opts || {};
    const log = client.log, save = opts.save || (async () => {}), exists = opts.exists || (async () => false);
    const stats = { processed: 0, skipped: 0, errors: 0 };
    await client.openSearch();
    let rows = await client.search(from, to);
    log('Tìm thấy ' + (client.total != null ? client.total : rows.length) + ' hồ sơ (trang 1: ' + rows.length + ')');
    let page = 1, prevSig = '';
    const maxPage = client.total ? Math.ceil(client.total / client.pageSize) : 999;
    while (rows.length) {
      client.check();
      const sig = rows.map((r) => r.maHoSo).join('|');
      if (sig === prevSig) { log('Trang ' + page + ' trùng trang trước, dừng'); break; }
      prevSig = sig;
      for (const row of rows) {
        client.check();
        if (await exists(row.maHoSo)) { stats.skipped++; log('Bỏ qua (đã có): ' + row.maHoSo); continue; }
        log('── ' + row.maHoSo + ' (' + row.ngayGui + ')');
        try {
          const { detail } = await client.openDetail(row.idx, rows.length, row.maHoSo);
          const cts = detail.rows.filter((r) => !r.excluded && r.docType !== 'SKIP');
          const paid = cts.filter((r) => /đã thanh toán/i.test(r.status));
          if (cts.length > paid.length) log('  Bỏ qua ' + (cts.length - paid.length) + ' chứng từ chưa "Đã thanh toán"');
          const out = { maHoSo: row.maHoSo, ngayGui: row.ngayGui, trangThai: 'Đã phê duyệt', chungTu: [], loi: [] };
          let first = true;
          for (const ct of paid) {
            client.check();
            if (!ct.hasPrint) { out.loi.push('CT ' + ct.number + ': thiếu nút In'); continue; }
            let ctx = null;
            try {
              ctx = await client.clickPrint(ct.index, detail.rowCount, first); first = false;
              let html = await client.fetchDialogHtml(ctx.dialogUrl);
              let type = Parser.classifyReportHtml(html);
              if (!type) { await sleep(500); html = await client.fetchDialogHtml(ctx.dialogUrl); type = Parser.classifyReportHtml(html); }
              if (!type) throw new Error('nội dung popup không nhận dạng được');
              const data = type === 'UNC' ? Parser.parseUnc(html) : Parser.parseGrdt(html);
              if (!data || !data.loai_chung_tu) throw new Error('không đọc được dữ liệu ' + type);
              out.chungTu.push({ soCT: ct.number, loai: data.loai_chung_tu, bieuMau: type, data });
              log('  ✓ ' + ct.number + ' ' + data.loai_chung_tu + ' – tổng ' + (data.tong_cong || '?'));
            } catch (e) { out.loi.push('CT ' + ct.number + ': ' + e.message); log('  ✗ CT ' + ct.number + ': ' + e.message); }
            finally { if (ctx) await client.closePrintPopup(ctx); }
          }
          await save(out);
          stats.processed++;
          await client.closeDetail();
        } catch (e) {
          if (e instanceof Stopped) throw e;
          stats.errors++; log('  ✗ Lỗi hồ sơ ' + row.maHoSo + ': ' + e.message);
          try { await client.closeDetail(); } catch (_) { /* bỏ qua */ }
        }
      }
      if (page >= maxPage) break;
      page++; rows = await client.goToPage(page);
      log('Trang ' + page + ': ' + rows.length + ' hồ sơ');
    }
    log('XONG: ' + stats.processed + ' hồ sơ đã đọc, ' + stats.skipped + ' bỏ qua, ' + stats.errors + ' lỗi');
    return stats;
  }

  const api = { IdvcClient, Stopped, sync, parseResultRows, parseDetail, totalRecords, vnDate, fragments };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.DvcIdvc = api;
})(typeof self !== 'undefined' ? self : this);
