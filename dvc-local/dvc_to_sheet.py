#!/usr/bin/env python3
"""Chạy TRÊN MÁY có vào được cổng DVC: đăng nhập, lấy danh sách hồ sơ ở màn
Giao nhận hồ sơ / Tiếp nhận (GNHSTiepNhanHoSo) rồi gửi lên Google Sheet qua web app Apps Script.

Dùng:
    python dvc_to_sheet.py                # hỏi mật khẩu, lấy danh sách, đẩy lên Sheet
    python dvc_to_sheet.py --dry-run      # chỉ in danh sách, không đẩy
Cấu hình: config.json (xem config.example.json). Mật khẩu KHÔNG lưu trong file;
nhập khi chạy hoặc đặt biến môi trường DVC_PASSWORD.
"""
from __future__ import annotations

import argparse
import getpass
import html as html_lib
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.parse import urljoin

import requests

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36')
ACTION = '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>action</s></k></m>'
def is_pending(status: str) -> bool:
    """'Chờ cán bộ kế toán tiếp nhận hồ sơ' => chờ; 'Cán bộ kế toán đã tiếp nhận hồ sơ' => không."""
    t = (status or '').lower()
    return 'chờ' in t and 'tiếp nhận' in t


EMPTY_RE = re.compile(r'Kh(?:&ocirc;|ô)ng c(?:&oacute;|ó) d(?:&#7919;|ữ) li(?:&#7879;|ệ)u', re.I)
VALUE_CHANGE = ('<m xmlns="http://oracle.com/richClient/comm"><k v="autoSubmit"><b>1</b></k>'
                '<k v="suppressMessageShow"><s>true</s></k><k v="type"><s>valueChange</s></k></m>')


# ---------------------------------------------------------------- parse HTML
def _attrs(tag: str) -> dict:
    tag = re.sub(r'^<\w+', '', tag)
    tag = re.sub(r'/?>$', '', tag)
    out = {}
    for m in re.finditer(r'''([\w:.-]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?''', tag):
        val = next((g for g in m.group(2, 3, 4) if g is not None), '')
        out[m.group(1).lower()] = val
    return out


def scan_page(page: str) -> dict:
    out = {'forms': [], 'inputs': [], 'selects': {}, 'viewstate': ''}
    skip = {'submit', 'button', 'image', 'file'}
    for t in re.findall(r'<form\b[^>]*>', page, re.I):
        out['forms'].append(_attrs(t))
    if not out['forms']:
        ca = re.search(r'<content\b[^>]*\baction="([^"]*)"', page)
        if ca:   # phản hồi XML một phần của ADF: action nằm ở thẻ <content>
            out['forms'].append({'action': ca.group(1), 'id': 'f1'})
    for t in re.findall(r'<input\b[^>]*>', page, re.I):
        a = _attrs(t)
        name = a.get('name')
        if not name:
            continue
        if name == 'javax.faces.ViewState':
            out['viewstate'] = html_lib.unescape(a.get('value', ''))
            continue
        if name == 'org.apache.myfaces.trinidad.faces.FORM':
            continue
        typ = (a.get('type') or 'text').lower()
        if typ in skip:
            continue
        if typ in ('checkbox', 'radio') and 'checked' not in a:
            continue
        out['inputs'].append((name, html_lib.unescape(a.get('value', ''))))
    for sm in re.finditer(r'<select\b([^>]*)>([\s\S]*?)</select>', page, re.I):
        sa = _attrs('<select ' + sm.group(1) + '>')
        name = sa.get('name')
        if not name:
            continue
        opts = []
        for om in re.finditer(r'<option\b([^>]*)>([\s\S]*?)</option>', sm.group(2), re.I):
            oa = _attrs('<option ' + om.group(1) + '>')
            text = html_lib.unescape(re.sub(r'<[^>]+>', '', om.group(2))).strip()
            opts.append({'value': html_lib.unescape(oa['value']) if 'value' in oa else text,
                         'text': text, 'selected': 'selected' in oa})
        out['selects'][name] = opts
        sel = next((o for o in opts if o['selected']), opts[0] if opts else None)
        if sel:
            out['inputs'].append((name, sel['value']))
    return out


def parse_profiles(raw: str) -> list[dict]:
    rows = []
    for tr in re.finditer(r'<tr\b([^>]*)>([\s\S]*?)</tr>', raw or '', re.I):
        body = tr.group(2)
        pm = re.search(r'H\d{2}_\d{7}_\w+', body)   # phần cuối dài hơn 10 ký tự, lấy đủ
        em = re.search(r'''\bid=["']([^"']*:pc1:t7:(\d+):j_id__ctru578pc2)["']''', body, re.I)
        if not pm or not em:
            continue
        idx = int(em.group(2))
        st = re.search(r'''\bid=["'][^"']*:pc1:t7:%d:cb51["'][^>]*(?:title|alt)=["']([^"']+)''' % idx,
                       raw, re.I)
        dt = re.search(r'\d{2}/\d{2}/\d{4}\s+\d{2}:\d{2}', html_lib.unescape(body))
        rows.append({'index': idx, 'profile_id': pm.group(0),
                     'status': html_lib.unescape(st.group(1)).strip() if st else '',
                     'sent_at': dt.group(0) if dt else ''})
    return sorted(rows, key=lambda r: r['index'])


# ---------------------------------------------------------------- phiên DVC
class DvcClient:
    def __init__(self, base: str, verify_ssl: bool, log=print):
        self.base = base.rstrip('/')
        self.verify = verify_ssl
        self.log = log
        self.s = requests.Session()
        # Giống bản gốc (edvc_requests): ADF trả dữ liệu dạng XML một phần, ta đọc trực tiếp từ đó.
        self.s.headers.update({'User-Agent': UA, 'Accept': '*/*', 'Accept-Language': 'vi-VN,vi;q=0.9',
                               'Adf-Rich-Message': 'true', 'Adf-Ads-Page-Id': '2',
                               'Origin': self.base})
        self.ctrl = ''
        self.home_ref = ''

    def _send(self, method: str, url: str, **kw):
        """GET/POST có tự thử lại khi máy chủ ngắt kết nối giữa chừng (lỗi 10054...)."""
        kw.setdefault('timeout', 90)
        kw.setdefault('verify', self.verify)
        last = None
        for attempt in range(4):
            try:
                r = self.s.request(method, url, **kw)
                r.raise_for_status()
                return r
            except (requests.exceptions.ConnectionError, requests.exceptions.ChunkedEncodingError,
                    requests.exceptions.Timeout) as e:
                last = e
                wait = 2 * (attempt + 1)
                print(f'    (bị ngắt kết nối ở {method} {url.split("?")[0][-45:]}, thử lại sau {wait}s...)')
                time.sleep(wait)
        raise RuntimeError(f'Mất kết nối tới DVC khi {method} {url.split("?")[0]}: {str(last)[:200]}')

    def _get(self, url, **kw):
        return self._send('GET', url, **kw)

    @staticmethod
    def _loopback_url(r):
        """Mô phỏng script 'loopback' của Oracle ADF (trình duyệt tự chạy JS, ta phải tự tính URL)."""
        text = r.text
        m = re.search(r"""_addParam\(\s*query\s*,\s*["']_afrLoop["']\s*,\s*["'](\d+)["']""", text)
        if not m:
            return None
        em = re.search(r'var\s+extraParams\s*=\s*\{([^}]*)\}', text)
        extra = dict(re.findall(r"""['"]([^'"]+)['"]\s*:\s*['"]([^'"]*)['"]""", em.group(1))) if em else {}
        base, _, query = r.url.partition('?')
        internal = {'_afrLoop', '_afrWindowMode', '_afrWindowId', '_afrRedirect'}
        pairs = []
        for part in query.split('#')[0].split('&'):
            if not part:
                continue
            k, _, v = part.partition('=')
            if k in internal:
                continue
            if k in extra:
                v = extra.pop(k)
            pairs.append((k, v))
        pairs += [('_afrLoop', m.group(1)), ('_afrWindowMode', '0'), ('_afrWindowId', 'null')]
        pairs += list(extra.items())
        return base + '?' + '&'.join(f'{k}={v}' for k, v in pairs)

    def _follow_redirects(self, r):
        """ADF chuyển trang bằng location.replace(...), <redirect>...</redirect> hoặc script loopback."""
        for _ in range(8):
            m = re.search(r"""location\.replace\(["']([^"']+)""", r.text)
            x = re.search(r'<redirect>([\s\S]*?)</redirect>', r.text)
            mr = re.search(r'''<meta[^>]+http-equiv=["']refresh["'][^>]+content=["'][^"']*url=([^"']+)''', r.text, re.I)
            if m:
                nxt = urljoin(r.url, html_lib.unescape(m.group(1)))
            elif mr:
                nxt = urljoin(r.url, html_lib.unescape(mr.group(1).strip()))
            elif x:
                nxt = urljoin(r.url, html_lib.unescape(x.group(1).strip()))
            else:
                nxt = self._loopback_url(r)
                if not nxt:
                    break
            r = self._get(nxt, headers={'Referer': r.url})
        return r

    def _dump(self, r, name='debug_login.html'):
        try:
            Path(__file__).with_name(name).write_text(
                f'<!-- URL: {r.url} | HTTP {r.status_code} -->\n' + r.text, encoding='utf-8')
            return name
        except OSError:
            return ''

    def login(self, username: str, password: str) -> None:
        self.s.cookies.clear()
        r = self._get(self.base + '/backend/faces/login')
        r = self._follow_redirects(r)
        c = re.search(r'_adf\.ctrl-state=([\w-]+)', r.url) or re.search(r'_adf\.ctrl-state=([\w-]+)', r.text)
        if not c:
            f = self._dump(r)
            raise RuntimeError(f'Không đọc được ctrl-state trang login (url={r.url[:120]}, '
                               f'mã {r.status_code}, dài {len(r.text)}). Đã lưu trang vào {f} - gửi file này cho người hỗ trợ.')
        login_ctrl = c.group(1)
        scan = scan_page(r.text)
        if not scan['viewstate']:
            f = self._dump(r)
            raise RuntimeError(f'Không đọc được ViewState trang login (url={r.url[:120]}). Đã lưu trang vào {f}.')
        data = {
            'r1:0:pt1:sf1:it1': username,
            'r1:0:pt1:sf1:it2': password,
            'org.apache.myfaces.trinidad.faces.FORM': 'f1',
            'javax.faces.ViewState': scan['viewstate'],
            'event': 'r1:0:pt1:sf1:cbLogin',
            'event.r1:0:pt1:sf1:cbLogin': ACTION,
            'oracle.adf.view.rich.PROCESS': 'r1',
        }
        res = self._send('POST', f'{self.base}/backend/faces/Home?_adf.ctrl-state={login_ctrl}',
                         data=data, headers={'Referer': r.url, 'Adf-Ads-Page-Id': '1'})
        if 'faces/login' in res.url.lower() or 'sf1:it1' in res.text.lower():
            raise RuntimeError('Đăng nhập thất bại (sai tài khoản/mật khẩu?)')
        res = self._follow_redirects(res)
        self.home_ref = res.url
        c2 = re.search(r'_adf\.ctrl-state=([\w-]+)', res.url)
        self.ctrl = c2.group(1) if c2 else login_ctrl

    def _fetch_intake(self):
        base = f'{self.base}/backend/faces/GNHSTiepNhanHoSo?_adf.ctrl-state={self.ctrl}'
        hdr = {'Referer': self.home_ref}
        r = self._follow_redirects(self._get(base, headers=hdr))
        last = r
        for _ in range(5):
            last = r
            if 'faces/login' in r.url.lower() or 'sf1:it1' in r.text.lower():
                f = self._dump(r, 'debug_intake.html')
                raise RuntimeError('Phiên bị mất / bị đưa về trang đăng nhập. Đã lưu trang vào ' + f)
            sc = scan_page(r.text)
            if sc['viewstate'] and sc['forms']:
                return r, sc
            lp = (re.search(r'"_afrLoop"\s*,\s*"(\d+)"', r.text)
                  or re.search(r'_afrLoop=(\d+)', r.text))
            if not lp:
                time.sleep(0.6)
            r = self._follow_redirects(self._get(base + (f'&_afrLoop={lp.group(1)}' if lp else ''), headers=hdr))
        sc = scan_page(last.text)
        f = self._dump(last, 'debug_intake.html')
        raise RuntimeError(
            f'Không đọc được form ADF màn tiếp nhận (url={last.url[:150]}, mã {last.status_code}, '
            f'dài {len(last.text)}, form={len(sc["forms"])}, viewstate={"có" if sc["viewstate"] else "không"}, '
            f'soc5={"có" if "soc5" in last.text else "không"}). '
            f'Đã lưu trang vào {f} - gửi file này cho người hỗ trợ.')

    def list_profiles(self) -> list[dict]:
        r, scan = self._fetch_intake()
        sel_name = next((n for n in scan['selects'] if n.endswith(':soc5')), None)
        if not sel_name:
            raise RuntimeError('Không tìm thấy lựa chọn số dòng hiển thị (soc5)')
        opts = scan['selects'][sel_name]
        opt = next((o for o in opts if o['value'] == '1000' or '1000' in o['text']), opts[-1])
        prefix = sel_name[:-len(':soc5')]
        form = scan['forms'][0]
        post_url = urljoin(r.url, html_lib.unescape(form.get('action', '')))
        pairs = [(k, v) for k, v in scan['inputs'] if k != sel_name]
        pairs += [
            (sel_name, opt['value']),
            ('org.apache.myfaces.trinidad.faces.FORM', form.get('id') or 'f1'),
            ('javax.faces.ViewState', scan['viewstate']),
            ('oracle.adf.view.rich.RENDER', ACTION),
            ('oracle.adf.view.rich.DELTAS', '{%s:pc1:t7={viewportSize=26}}' % prefix),
            ('event', sel_name),
            ('event.' + sel_name, VALUE_CHANGE),
            ('oracle.adf.view.rich.PROCESS', sel_name),
        ]
        self._send('POST', post_url, data=pairs, headers={
            'Referer': r.url, 'Accept': '*/*', 'Adf-Ads-Page-Id': '2',
            'Adf-Rich-Message': 'true', 'Origin': self.base})
        for _ in range(4):
            r2, _sc = self._fetch_intake()
            rows = parse_profiles(r2.text)
            self.last_list_page = r2
            if not rows and EMPTY_RE.search(r2.text):
                return []
            if rows or re.search(r'''['"]rows['"]\s*:\s*1000''', r2.text):
                return rows
            time.sleep(0.4)
        raise RuntimeError('Không tải được danh sách hồ sơ')


# ---------------------------------------------------------------- đẩy lên Sheet
def push_to_sheet(cfg: dict, rows: list[dict]) -> dict:
    r = requests.post(cfg['webapp_url'], timeout=120, allow_redirects=True,
                      headers={'Content-Type': 'application/json'},
                      data=json.dumps({'token': cfg['token'], 'rows': rows}))
    r.raise_for_status()
    try:
        return r.json()
    except ValueError:
        raise RuntimeError('Apps Script không trả JSON (kiểm tra quyền truy cập của web app): '
                           + r.text[:200])


def load_config(path: Path) -> dict:
    if not path.exists():
        sys.exit(f'Chưa có {path}. Sao chép config.example.json thành config.json và điền thông tin.')
    cfg = json.loads(path.read_text(encoding='utf-8'))
    cfg.setdefault('base_url', 'https://dvc.vst.gov.vn')
    cfg.setdefault('verify_ssl', False)   # bản gốc cũng tắt kiểm tra SSL
    return cfg


def ensure_username(cfg: dict, path: Path) -> None:
    """Hỏi tên đăng nhập lần đầu và nhớ lại (mật khẩu thì không bao giờ lưu)."""
    u = (cfg.get('username') or '').strip()
    if u and not u.startswith('ten_dang_nhap'):
        return
    u = input('Nhập tên đăng nhập DVC: ').strip()
    if not u:
        sys.exit('Chưa nhập tên đăng nhập.')
    cfg['username'] = u
    try:
        path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding='utf-8')
    except OSError:
        pass


def run(args) -> int:
    cfg_path = Path(args.config)
    cfg = load_config(cfg_path)
    if not cfg.get('verify_ssl'):
        import urllib3
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    ensure_username(cfg, cfg_path)

    password = os.environ.get('DVC_PASSWORD') or getpass.getpass(
        f"Nhập mật khẩu DVC của {cfg['username']} (gõ không hiện chữ, xong bấm Enter): ")
    client = DvcClient(cfg['base_url'], cfg['verify_ssl'])
    print('[*] Đang đăng nhập...')
    client.login(cfg['username'], password)
    print('[*] Đang lấy danh sách hồ sơ...')
    rows = client.list_profiles()
    if not rows:
        lp = getattr(client, 'last_list_page', None)
        if lp is not None:
            f = client._dump(lp, 'debug_list.html')
            print(f'[!] Danh sách rỗng. Nếu trên web DVC có hồ sơ, hãy gửi file {f} cho người hỗ trợ.')
    pending = [r for r in rows if is_pending(r['status'])]
    by_status = {}
    for r in rows:
        by_status[r['status'] or '(không rõ)'] = by_status.get(r['status'] or '(không rõ)', 0) + 1
    detail = ', '.join(f'{k}: {v}' for k, v in by_status.items())
    print(f'[✓] Tổng {len(rows)} hồ sơ' + (f', trong đó {detail}' if detail else ''))
    for r in pending[:20]:
        print(f"    {r['profile_id']}  {r['status']}  {r['sent_at']}")
    if args.dry_run:
        return 0
    print('[*] Đang đẩy lên Google Sheet...')
    res = push_to_sheet(cfg, rows)
    if not res.get('ok'):
        raise RuntimeError('Lỗi từ Apps Script: ' + str(res.get('error')))
    pend = {}
    for r in pending:
        pend[r['status']] = pend.get(r['status'], 0) + 1
    pend_txt = ', '.join(f'{n} {k}' for k, n in pend.items()) or '0 hồ sơ chờ tiếp nhận'
    print(f"[✓] XONG. Đã ghi {res.get('total')} dòng ({pend_txt}).")
    print('    Mở Google Sheet: ' + str(res.get('sheetUrl')))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--config', default=str(Path(__file__).with_name('config.json')))
    ap.add_argument('--dry-run', action='store_true', help='chỉ in danh sách, không đẩy lên Sheet')
    args = ap.parse_args()
    try:
        return run(args)
    except requests.exceptions.ConnectionError as e:
        print('\n[LỖI] Không kết nối được. Nếu là cổng DVC: kiểm tra máy đang trong mạng/VPN vào được DVC.')
        print('Chi tiết: ' + str(e)[:300])
    except Exception as e:  # noqa: BLE001
        print('\n[LỖI] ' + str(e)[:500])
    return 1


if __name__ == '__main__':
    sys.exit(main())
