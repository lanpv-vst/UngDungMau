# Source Generated with Decompyle++
# File: edvc_requests.pyc (Python 3.9)

'''eDVC requests client — cào dữ liệu DVC bằng HTTP thuần (không cần browser).

Protocol được reverse-engineer từ file capture dvc.vst.gov.vn.har:

  1. GET  /backend/faces/YCTTTimKiemDonGian
        -> HTML chứa _adf.ctrl-state + javax.faces.ViewState
  2. POST tìm kiếm (event=pt1:r1:0:cb4) kèm form fields:
        pt1:r1:0:id4=TỪ NGÀY, pt1:r1:0:id3=ĐẾN NGÀY,
        pt1:r1:0:smc2=6 ("Đã được LĐ KBNN phê duyệt")
        -> XML partial chứa bảng kết quả (Mã hồ sơ + ngày gửi)
  3. POST mở chi tiết hồ sơ dòng N (event=pt1:r1:0:pc1:t1:N:ot1)
        -> XML CDATA chứa HTML "Chi tiết thông tin hồ sơ giao nhận"
           (trong đó có bảng chứng từ + các nút In pc3:t1:K:cb12)
  4. POST nút In chứng từ K (event=pt1:r1:1:pc3:t1:K:cb12)
        -> XML chứa \'_dialogURL\':\'/backend/faces/adf.dialog-request?...\'
  5. GET  _dialogURL            -> trang loopback (chứa số _afrLoop)
     GET  _dialogURL&_afrLoop=X&_afrWindowMode=1&_afrWindowId=null
        -> HTML ĐẦY ĐỦ của chứng từ (jrcel cells) -> edvc_parser parse!
  6. POST đóng popup (event ...cb12 type=return; rồi afr::DlgSrvPopupCtnr popupRemove)
  7. POST Quay lại (event=pt1:r1:1:cb10) -> về danh sách
  8. POST ô Trang bằng EnterEvent/fvalue để nhảy trực tiếp tới trang đích

Cookies lấy từ phiên đăng nhập thật (file JSON hoặc chuỗi paste vào GUI).
'''
from __future__ import annotations
import json
import math
import re
import time
import urllib3
from datetime import datetime
from pathlib import Path
from typing import Optional
from urllib.parse import urljoin, urlsplit
import requests
from edvc_db import EDVCDb
from edvc_parser import classify_report_html, extract_contract_numbers, is_excluded_document_name, parse_grdt, parse_unc
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
VERIFY_SSL = False
BASE = 'https://dvc.vst.gov.vn'
LOGIN_URL = BASE + '/backend/faces/login'
HOME_URL = BASE + '/backend/faces/Home'
SEARCH_URL = BASE + '/backend/faces/YCTTTimKiemDonGian'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
_ACTION_PAYLOAD = '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>action</s></k></m>'
_RETURN_PAYLOAD = '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>return</s></k></m>'
_FORM_BASE = [
    ('pt1:r1:0:it7', ''),
    ('pt1:r1:0:smc2', '6'),
    ('pt1:r1:0:it17', ''),
    ('pt1:r1:0:soc4', '0'),
    ('pt1:r1:0:it2', ''),
    ('pt1:r1:0:it1', ''),
    ('pt1:r1:0:id6', ''),
    ('pt1:r1:0:id1', ''),
    ('pt1:r1:0:id7', ''),
    ('pt1:r1:0:id2', ''),
    ('pt1:r1:0:id4', ''),
    ('pt1:r1:0:id3', ''),
    ('pt1:r1:0:j_id__ctru73pc2', ''),
    ('pt1:r1:0:j_id__ctru76pc2', ''),
    ('pt1:r1:0:it3', ''),
    ('pt1:r1:0:it5', ''),
    ('pt1:r1:0:it4', ''),
    ('pt1:r1:0:it6', ''),
    ('pt1:r1:0:j_id__ctru94pc2', ''),
    ('pt1:r1:0:soc6', '0'),
    ('pt1:r1:0:j_id__ctru106pc2', ''),
    ('pt1:r1:0:soc2', ''),
    ('pt1:r1:0:soc5', ''),
    ('pt1:r1:0:soc55', '0'),
    ('pt1:r1:0:soc85', '1'),
    ('pt1:r1:0:smc1', '0'),
    ('pt1:r1:0:smc1', '1'),
    ('pt1:r1:0:smc1', '2'),
    ('pt1:r1:0:smc1', '3'),
    ('pt1:r1:0:j_id__ctru213pc2', '1'),
    ('pt1:r1:0:soc3', '2')]
_RE_MAHSO = re.compile('H\\d{2}_\\d{7}_\\d{10}')
_RE_SOCT = re.compile('\\d{6}_\\d{7}_\\d{7}')
_RE_DATE_TIME = re.compile('\\d{2}/\\d{2}/\\d{4}(?:\\s+\\d{2}:\\d{2})?')
_RE_CB12 = re.compile('pt1:r1:1:pc3:t1:(\\d+):cb12')
_RE_SMC2_OPTION = re.compile('name=["\\\']pt1:r1:0:smc2["\\\']\\s+value=["\\\']([^"\\\']*)["\\\']\\s+_adfTrueVal=["\\\']([^"\\\']*)["\\\']')
_STATUS_LABEL_TARGET = 'Đã được LĐ KBNN phê duyệt'

class DvcRequestsClient:
    '''Client HTTP thuần thay thế Selenium — đi đúng luồng C# HistoricalSync.'''
    
    def __init__(self = None, db = None, log_fn = None, base_url = (None, BASE)):
        self.db = db
        if not log_fn:
            pass
        self._log = print
        if not base_url:
            pass
        self.base_url = BASE.rstrip('/')
        self.login_url = self.base_url + '/backend/faces/login'
        self.home_url = self.base_url + '/backend/faces/Home'
        self.search_base_url = self.base_url + '/backend/faces/YCTTTimKiemDonGian'
        if not urlsplit(self.base_url).hostname:
            pass
        self.cookie_domain = 'dvc.vst.gov.vn'
        self.s = requests.Session()
        self.s.headers.update({
            'User-Agent': UA,
            'Accept': '*/*',
            'Accept-Language': 'vi-VN,vi;q=0.9',
            'Adf-Rich-Message': 'true',
            'Adf-Ads-Page-Id': '2',
            'Origin': self.base_url })
        self.viewstate = None
        self._status_value = '6'
        self.search_url = self.search_base_url
        self._page_referer = self.search_base_url
        self._ecid = None
        self._stop = False
        self._current_page = 1
        self._form_pairs = list(_FORM_BASE)

    
    def _pairs_with_dates(self = None, from_date = None, to_date = None):
pass  # DECOMPILE FAILED: _pairs_with_dates

    
    def _set_pair(pairs = None, key = None, value = staticmethod):
        '''Đổi một field form, hoặc thêm mới nếu giao diện ADF chưa khai báo sẵn.'''
        for name, _ in enumerate(pairs):
            if name == key:
                pairs[i] = (name, value)
                return None
            pairs.append((key, value))
            return None

    _set_pair = None(_set_pair)
    
    def set_cookie_string(self = None, raw = None):
pass  # DECOMPILE FAILED: set_cookie_string

    
    def save_cookies(self = None, path = None):
        Path(path).write_text(json.dumps(requests.utils.dict_from_cookiejar(self.s.cookies), False, 1, **('ensure_ascii', 'indent')), 'utf-8', **('encoding',))

    
    def load_cookies(self = None, path = None):
pass  # DECOMPILE FAILED: load_cookies

    
    def has_session(self = None):
        return any((lambda .0: for c in .0:
c.name in ('JSESSIONID', 'DVCBEJSESSIONID'))(self.s.cookies))

    
    def _is_login_page(url = None, text = None):
        if not text:
            pass
        lowered = ''.casefold()
        if ('sf1:it1' in lowered or 'sf1:it2' in lowered) and 'sf1:it1' in lowered:
            pass
        login_form = 'cblogin' in lowered
        invalid_message = None((lambda .0 = None: for message in .0:
message in lowered)(('tên đăng nhập hoặc mật khẩu không đúng', 'mật khẩu không đúng', 'đăng nhập thất bại', 'invalid username', 'invalid password')))
        if not url:
            pass
        if not '/faces/login' in ''.casefold() and login_form:
            pass
        return invalid_message

    _is_login_page = None(_is_login_page)
    
    def login(self = None, username = None, password = None):
        '''Đăng nhập Oracle ADF trực tiếp, không cần Selenium/Chrome.'''
        import html as _html
        if not username:
            pass
        username = ''.strip()
        if not username or password:
            self._log('[!] Tài khoản và mật khẩu không được để trống.')
            return False
        None.s.cookies.clear()
        self.viewstate = None
        self.search_url = self.search_base_url
        self._page_referer = self.search_base_url
        self._ecid = None
        
        try:
            r = self.s.get(self.login_url, 60, VERIFY_SSL, **('timeout', 'verify'))
            for _ in range(4):
                redirect = re.search('location\\.replace\\(["\\\']([^"\\\']+)', r.text)
                xml_redirect = re.search('<redirect>([\\s\\S]*?)</redirect>', r.text)
                if redirect:
                    next_url = urljoin(r.url, _html.unescape(redirect.group(1)))
                elif xml_redirect:
                    next_url = urljoin(r.url, _html.unescape(xml_redirect.group(1).strip()))
                
            r = self.s.get(next_url, 60, VERIFY_SSL, {
                'Referer': r.url }, **('timeout', 'verify', 'headers'))
            continue
            viewstate = re.search('name=["\\\']javax\\.faces\\.ViewState["\\\'][^>]*value=["\\\']([^"\\\']+)', r.text)
            if not viewstate:
                viewstate = re.search('value=["\\\']([^"\\\']+)["\\\'][^>]*name=["\\\']javax\\.faces\\.ViewState["\\\']', r.text)
            ctrl = re.search('_adf\\.ctrl-state=([\\w-]+)', r.url)
            if not ctrl:
                ctrl = re.search('_adf\\.ctrl-state=([\\w-]+)', r.text)
            if not viewstate or ctrl:
                self._log(f'''[!] Không đọc được trạng thái trang đăng nhập (url={r.url[:100]}).''')
        finally:
            return False
            post_url = f'''{self.login_url}?_adf.ctrl-state={ctrl.group(1)}'''
            payload = [
                ('r1:0:pt1:sf1:it1', username),
                ('r1:0:pt1:sf1:it2', password),
                ('org.apache.myfaces.trinidad.faces.FORM', 'f1'),
                ('javax.faces.ViewState', _html.unescape(viewstate.group(1))),
                ('event', 'r1:0:pt1:sf1:cbLogin'),
                ('event.r1:0:pt1:sf1:cbLogin', _ACTION_PAYLOAD),
                ('oracle.adf.view.rich.PROCESS', 'r1')]
            login_response = self.s.post(post_url, payload, 60, VERIFY_SSL, {
                'Referer': r.url,
                'Adf-Ads-Page-Id': '1' }, **('data', 'timeout', 'verify', 'headers'))
            login_response.raise_for_status()
            if self._is_login_page('', login_response.text):
                self._log('[!] Đăng nhập không thành công. Kiểm tra lại tài khoản/mật khẩu.')
            return False
            if not login_response.headers.get('X-ORACLE-DMS-ECID'):
                pass
            ecid = login_response.headers.get('Adf-Context-Id')
            if ecid:
                self._ecid = ecid
            target = self.home_url
            redirect = re.search('<redirect>([\\s\\S]*?)</redirect>', login_response.text)
            if redirect:
                target = urljoin(self.base_url + '/', _html.unescape(redirect.group(1).strip()))
            home = self.s.get(target, 60, VERIFY_SSL, {
                'Referer': r.url }, **('timeout', 'verify', 'headers'))
            home.raise_for_status()
            home_path = urlsplit(home.url).path.rstrip('/').casefold()
            if home_path.endswith('/backend/faces/home') or self._is_login_page(home.url, home.text):
                self._log('[!] Đăng nhập không thành công. Kiểm tra lại tài khoản/mật khẩu.')
            return False
            if not self.open_search():
                self._log('[!] Đăng nhập không thành công hoặc tài khoản không có quyền tra cứu.')
            return False
            return True
            except requests.RequestException:
                e = None
                
                try:
                    self._log(f'''[!] Lỗi kết nối khi đăng nhập: {str(e).splitlines()[0]}''')
                finally:
                    e = None
                    del e
                    return False
                    e = None
                    del e
                    except Exception:
                        e = None
                        
                        try:
                            self._log(f'''[!] Lỗi đăng nhập: {str(e).splitlines()[0]}''')
                        finally:
                            e = None
                            del e
                            return False
                            e = None
                            del e
                            return None




    
    def _sync_viewstate(self = None, xml = None):
        '''ADF trả ViewState mới trong <span id="f1::postscript"> sau mỗi post —
        phải cập nhật liên tục, nếu không các post sau bị coi là hết hạn.'''
        m = re.search('javax\\.faces\\.ViewState"[^>]*value="([^"]+)"', xml)
        if m and m.group(1) != self.viewstate:
            self.viewstate = m.group(1)

    
    def _post_event(self, pairs, event_id, payload = None, process = None, render = None, deltas = (_ACTION_PAYLOAD, None, None, None, None), extra = {
        'pairs': 'list[tuple[str, str]]',
        'event_id': 'str',
        'payload': 'str',
        'process': 'Optional[str]',
        'render': 'Optional[str]',
        'deltas': 'Optional[str]',
        'extra': 'Optional[list[tuple[str, str]]]',
        'return': 'str' }):
        data = list(pairs)
        data.append(('org.apache.myfaces.trinidad.faces.FORM', 'f1'))
        if not self.viewstate:
            pass
        data.append(('javax.faces.ViewState', ''))
        if render:
            data.append(('oracle.adf.view.rich.RENDER', render))
        if deltas:
            data.append(('oracle.adf.view.rich.DELTAS', deltas))
        data.append(('event', event_id))
        data.append(('event.' + event_id, payload))
        if not process:
            pass
        data.append(('oracle.adf.view.rich.PROCESS', 'pt1:r1'))
        if extra:
            data.extend(extra)
        r = self.s.post(self.search_url, data, 60, VERIFY_SSL, {
            'Referer': self._page_referer }, **('data', 'timeout', 'verify', 'headers'))
        r.raise_for_status()
        if not r.headers.get('X-ORACLE-DMS-ECID'):
            pass
        ecid = r.headers.get('Adf-Context-Id')
        if ecid:
            self._ecid = ecid
        self._sync_viewstate(r.text)
        return r.text

    
    def _fragments(xml = None):
        '''Nối tất cả <![CDATA[...]]> trong ADF partial XML thành HTML.'''
        return ''.join(re.findall('<!\\[CDATA\\[([\\s\\S]*?)\\]\\]>', xml))

    _fragments = None(_fragments)
    
    def _detect_status_value(cls = None, html = None):
        '''Dò `value` checkbox smc2 ứng với nhãn \'Đã được LĐ KBNN phê duyệt\'.

        Danh sách trạng thái và chỉ số value của mỗi trạng thái phụ thuộc vai
        trò tài khoản (vd tài khoản trạm CN chỉ có value 0-3, trong đó value=1
        là "Đã được LĐ KBNN phê duyệt"; tài khoản khác có thể là value=6).
        Không được hard-code — phải đọc lại theo từng phiên đăng nhập.
        '''
        import html as _html
        target = _STATUS_LABEL_TARGET.casefold()
        if not html:
            pass
        for m in _RE_SMC2_OPTION.finditer(''):
            value = m.group(1)
            label = _html.unescape(m.group(2))
            if label.strip().casefold() == target:
                return value
            return None

    _detect_status_value = None(_detect_status_value)
    
    def open_search(self = None):
        '''GET trang tìm kiếm — xử lý các dạng phản hồi ADF:

        1. HTML thật (có ViewState) -> dùng luôn.
        2. XML <redirect>/backend/faces/...?_adf.ctrl-state=X&_afrLoop=N</redirect>
           -> GET theo URL đó.
        3. Trang JS loopback (sinh _afrLoop) -> GET lại với &_afrLoop=N.
        '''
        import html as _html
        
        def find_vs(doc = None):
            return re.search('javax\\.faces\\.ViewState"[^>]*value="([^"]+)"', doc)

        r = self.s.get(self.search_base_url, 60, VERIFY_SSL, **('timeout', 'verify'))
        html = r.text
        if self._is_login_page(r.url, html):
            self._log('[!] Phiên đăng nhập không hợp lệ. Kiểm tra lại tài khoản/mật khẩu.')
            return False
        m = None(html)
        for _ in range(3):
            if m:
                pass
            else:
                mr = re.search('<redirect>([\\s\\S]*?)</redirect>', html)
                if not re.search('"_afrLoop",\\s*"(\\d+)"', html):
                    pass
                ml = re.search('_afrLoop=(\\d+)', html)
                if mr:
                    redir = _html.unescape(mr.group(1).strip())
                    next_url = urljoin(self.base_url + '/', redir)
                elif ml and '_afrLoop' not in r.url:
                    sep = '&' if '?' in r.url else '?'
                    next_url = f'''{r.url}{sep}_afrLoop={ml.group(1)}&_afrWindowMode=0&_afrWindowId=null'''
                
        
        try:
            r = self.s.get(next_url, 60, VERIFY_SSL, {
                'Referer': self._page_referer }, **('timeout', 'verify', 'headers'))
            html = r.text
        finally:
            pass
        except Exception:
            e = None
            
            try:
                self._log(f'''[!] Lỗi theo redirect: {str(e).splitlines()[0]}''')
            finally:
                e = None
                del e
                return False
                e = None
                del e
                m = find_vs(html)
                continue
                if not m:
                    if 'Tên đăng nhập' in html or 'Đăng nhập' in html[:800]:
                        self._log('[!] Bị đá về trang đăng nhập — phiên hết hạn, bấm [Đăng nhập] lại.')
                    else:
                        self._log('[!] Không đọc được trạng thái trang tìm kiếm.')
                    return False
                self._page_referer = None.url
                self.viewstate = m.group(1)
                cs = re.findall('_adf\\.ctrl-state=(\\w+)', html)
                ctrl_state = cs[-1] if cs else None
                if ctrl_state:
                    self.search_url = f'''{self.search_base_url}?_adf.ctrl-state={ctrl_state}'''
                detected = self._detect_status_value(html)
                if detected:
                    if detected != self._status_value:
                        self._log(f'''  [i] Trạng thái lọc \'Đã được LĐ KBNN phê duyệt\' = value {detected} (theo vai trò tài khoản này).''')
                    self._status_value = detected
                else:
                    self._log(f'''  [!] Không dò được value trạng thái \'Đã được LĐ KBNN phê duyệt\' — dùng mặc định {self._status_value} (có thể không đúng cho tài khoản này).''')
                return True



    
    def next_page(self = None):
        '''Sang trang kế bằng EnterEvent của ô nhập số trang.'''
        return self.go_to_page(self._current_page + 1)

    
    def go_to_page(self = None, target_page = None):
        '''Nhập số trang và nhấn Enter như giao diện web, rồi xác minh response.'''
        page_field = 'pt1:r1:0:j_id__ctru213pc2'
        if target_page < 1:
            raise ValueError('Số trang phải từ 1 trở lên')
        total = getattr(self, '_total_records', None)
        if not getattr(self, '_page_size', 25):
            pass
        page_size = 25
        if total:
            max_page = math.ceil(total / page_size)
            if target_page > max_page:
                raise ValueError(f'''Trang {target_page} vượt quá tổng số {max_page} trang''')
        if target_page == self._current_page:
            return self._parse_result_rows(getattr(self, '_last_list_xml', ''))
        pairs = None(self._form_pairs)
        self._set_pair(pairs, page_field, str(target_page))
        payload = f'''<m xmlns="http://oracle.com/richClient/comm"><k v="_custom"><b>1</b></k><k v="fvalue"><s>{target_page}</s></k><k v="type"><s>EnterEvent</s></k></m>'''
        expected = min(page_size, total - (target_page - 1) * page_size) if total else None
        best_xml = ''
        best_rows = []
        for attempt in range(3):
            xml = self._post_event(pairs, page_field, payload, page_field, '{pt1:r1:0:pc1:t1={viewportSize=26,rows=25}}', **('payload', 'process', 'deltas'))
            rendered_page = self._page_from_response(xml)
            if rendered_page != target_page:
                if rendered_page is not None:
                    self._current_page = rendered_page
                    self._set_pair(self._form_pairs, page_field, str(rendered_page))
                if not rendered_page:
                    pass
                raise RuntimeError(f'''Máy chủ trả sai trang: yêu cầu {target_page}, nhận {'không rõ'}''')
            rows = self._parse_result_rows(xml)
            if len(rows) > len(best_rows):
                best_xml = xml
                best_rows = rows
            if expected is None or len(rows) >= expected:
                pass
            elif attempt < 2:
                self._log(f'''  [!] Trang {target_page} mới tải {len(rows)}/{expected} hồ sơ; thử lại {attempt + 2}/3...''')
                time.sleep(0.5)
                continue
                if not best_xml:
                    pass
        self._last_list_xml = xml
        self._current_page = target_page
        self._set_pair(self._form_pairs, page_field, str(target_page))
        rows = best_rows
        if expected is not None and len(rows) < expected:
            if not rows:
                raise RuntimeError(f'''Trang {target_page}: không tải được hồ sơ nào''')
            self._log(f'''  [!] Trang {target_page}: chỉ đọc được {len(rows)}/{expected} hồ sơ sau 3 lần; tiếp tục các hồ sơ đọc được thay vì hủy cả phạm vi.''')
        indexes = (lambda .0: [ row_idx for row_idx, _ in .0 ])(rows)
        if indexes != list(range(len(rows))):
            self._log(f'''  [!] Trang {target_page}: chỉ số dòng không liên tục {indexes}; vẫn xử lý các dòng hợp lệ.''')
        return rows

    
    def _page_from_response(xml = None):
        '''Đọc số trang ADF vừa render từ field current-page trong partial response.'''
        patterns = ('j_id__ctru213pc2[^>]{0,600}?value=["\\\'](\\d+)', 'j_id__ctru213pc2[^>]{0,600}?>\\s*(\\d+)\\s*<')
        for pattern in patterns:
            if not xml:
                pass
            match = re.search(pattern, '', re.I)
            if match:
                return int(match.group(1))
            return None

    _page_from_response = None(_page_from_response)
    
    def _restore_page(self = None, target_page = None):
        '''cb10 thường trả về trang 1; nhập trực tiếp trang cần khôi phục.'''
        if self._current_page == target_page:
            return True
        self.go_to_page(target_page)
        :
            if self._current_page == target_page:
                return True
            self.go_to_page(target_page)
            
            return self._current_page == target_page
        return self._current_page == target_page

    
    def search(self = None, from_date = None, to_date = None):
        '''POST cb3 (mở panel) + cb4 (Tìm kiếm với từ/đến ngày).'''
        self._last_search_xml = ''
        panel_pairs = list(_FORM_BASE)
        self._set_pair(panel_pairs, 'pt1:r1:0:smc2', self._status_value)
        self._post_event(panel_pairs, 'pt1:r1:0:cb3', 'pt1:r1', **('process',))
        pairs = self._pairs_with_dates(from_date, to_date)
        self._set_pair(pairs, 'pt1:r1:0:smc2', self._status_value)
        self._current_page = 1
        self._set_pair(pairs, 'pt1:r1:0:j_id__ctru213pc2', '1')
        xml = self._post_event(pairs, 'pt1:r1:0:cb4', 'pt1:r1', **('process',))
        self._form_pairs = pairs
        self._last_search_xml = xml
        self._last_list_xml = xml
        rows = self._parse_result_rows(xml)
        if not self.total_records(xml):
            pass
        self._total_records = len(rows)
        if not len(rows):
            pass
        self._page_size = 25
        return rows

    
    def _parse_result_rows(self = None, xml = None):
        '''Trích [(idx, (MaHoSo, NgayGui))] từ XML kết quả tìm kiếm.

        Cấu trúc ADF mỗi dòng: cột "Ngày gửi" (link ngày) xuất hiện TRƯỚC
        link Mã hồ sơ (t1:N:ot1), nên ngày của dòng N = ngày gần nhất trước vị trí ot1 N.
        '''
        anchors = []
        seen_idx = set()
        for m in re.finditer('pc1:t1:(\\d+):ot1', xml):
            idx = int(m.group(1))
            if idx in seen_idx:
                continue
            seen_idx.add(idx)
            anchors.append((idx, m.start()))
        rows = []
        for idx, pos in anchors:
            mh = _RE_MAHSO.search(xml[pos:pos + 300])
            dt = None
            for dm in _RE_DATE_TIME.finditer(xml, max(0, pos - 4000), pos):
                dt = dm.group(0)
            rows.append((idx, (mh.group(0), dt.strip() if mh or dt else '')))
        rows.sort((lambda r: r[0]), **('key',))
        return rows

    
    def total_records(xml = None):
        """Đọc 'Tổng số bản ghi : N' (text có thể bị HTML-encode)."""
        m = re.search('b&#7843;n ghi[\\s\\S]{0,300}?>:\\s*([\\d.,]+)<', xml)
        if not m:
            m = re.search('b[ảa]n ghi[\\s\\S]{0,300}?[:>]\\s*([\\d.,]+)<', xml)
        if m:
            
            try:
                pass
            finally:
                return None
                except ValueError:
                    return None
                return None


    total_records = None(total_records)
    
    def open_detail(self = None, row_idx = None, total_rows = None, expect_ma_ho_so = (25, '')):
pass  # DECOMPILE FAILED: open_detail

    
    def _qhns(so_or_hs = None):
        '''Lấy MaQHNS từ Số chứng từ (XXXXXX_QHNS_XXX) hoặc Mã hồ sơ (Hxx_QHNS_...).'''
        if not so_or_hs:
            pass
        parts = ''.split('_')
        if len(parts) >= 2:
            return parts[1]

    _qhns = None(_qhns)
    
    def _foreign_cts(cls = None, fragment = None, ma_ho_so = classmethod):
pass  # DECOMPILE FAILED: _foreign_cts

    _foreign_cts = None(_foreign_cts)
    
    def _fetch_stream(self = None):
        '''GET Adf-Rich-Message (giống HAR #139): trả về fragment chứa bảng chứng từ.

        Bắt buộc kèm &_afrECID (từ header của POST trước) nếu có — không thì
        server trả nội dung CŨ (stream stale).
        '''
        
        try:
            quote = quote
            import urllib.parse
            url = self.search_url + '&Adf-Rich-Message=true' + f'''&unique={int(time.time() * 1000)}'''
            if getattr(self, '_ecid', None):
                url += '&_afrECID=' + quote(self._ecid, '', **('safe',))
            if not self.viewstate:
                pass
            url += '&oracle.adf.view.rich.STREAM=pt1:r1:1:pc1:gnTl,pt1:r1:1:pc3:t1,pt1:r1:1:pc4:t3&javax.faces.ViewState=' + ''
            r = self.s.get(url, 60, VERIFY_SSL, {
                'Referer': self._page_referer,
                'Cache-Control': 'no-cache',
                'Pragma': 'no-cache' }, **('timeout', 'verify', 'headers'))
            r.raise_for_status()
            if not r.headers.get('X-ORACLE-DMS-ECID'):
                pass
            ecid = r.headers.get('Adf-Context-Id')
            if ecid:
                self._ecid = ecid
        finally:
            return None
            except Exception:
                e = None
                
                try:
                    self._log(f'''  [!] Tải dữ liệu bổ sung lỗi: {str(e).splitlines()[0]}''')
                finally:
                    e = None
                    del e
                    return ''
                    e = None
                    del e
                    return None



    
    def parse_detail(fragment = None):
        '''Parse từng `<tr>` chứng từ, ghép số/type/status/nút In theo cùng row index.'''
        import html as _html
        import unicodedata
        info = {
            'ma_ho_so': '',
            'chung_tu': [],
            'rows': [],
            'row_count': 0,
            'table_loaded': False,
            'attachments': [] }
        fragment = re.sub('(?is)<script[\\s\\S]*?</script>', '', fragment)
        m = _RE_MAHSO.search(fragment)
        if m:
            info['ma_ho_so'] = m.group(0)
        info['attachments'] = re.findall('gnTl:\\d+:dc_it2"[^>]*value="([^"]+)"', fragment)
        for loaded in re.finditer('<div\\b[^>]*\\bid=["\\\']pt1:r1:1:pc3:t1::dataW["\\\'][^>]*>\\s*<table\\b([^>]*)>', fragment, re.I):
            info['table_loaded'] = True
            count = re.search('_rowCount=["\\\'](\\d+)["\\\']', loaded.group(1), re.I)
            if count:
                info['row_count'] = max(info['row_count'], int(count.group(1)))
                continue
                
                def element_text(row_html = None, index = None, suffix = None):
                    match = re.search(f'''<a\\b[^>]*\\bid=["\\\']pt1:r1:1:pc3:t1:{index}:{suffix}["\\\'][^>]*>([\\s\\S]*?)</a>''', row_html, re.I)
                    if not match:
                        return ''
                    value = None.unescape(re.sub('<[^>]+>', '', match.group(1)))
                    return unicodedata.normalize('NFC', re.sub('\\s+', ' ', value).strip())

                rows_by_index = { }
                for table in re.finditer('<table\\b([^>]*)>([\\s\\S]*?)</table>', fragment, re.I):
                    (attrs, body) = table.groups()
                    if 'pt1:r1:1:pc3:t1:' not in body:
                        continue
                    info['table_loaded'] = True
                    count = re.search('_rowCount=["\\\'](\\d+)["\\\']', attrs, re.I)
                    if count:
                        info['row_count'] = max(info['row_count'], int(count.group(1)))
                    for tr in re.finditer('<tr\\b([^>]*)>([\\s\\S]*?)</tr>', body, re.I):
                        (tr_attrs, row_html) = tr.groups()
                        index_match = re.search('_afrRK=["\\\'](\\d+)["\\\']', tr_attrs, re.I)
                        if not index_match:
                            index_match = re.search('pc3:t1:(\\d+):(?:cl8|cl10|cl12|cb12)', row_html)
                        if not index_match:
                            continue
                        index = int(index_match.group(1))
                        number = element_text(row_html, index, 'cl8')
                        type_text = element_text(row_html, index, 'cl10').casefold()
                        status = element_text(row_html, index, 'cl12')
                        excluded = is_excluded_document_name(type_text)
                        doc_type = ''
                        if excluded:
                            doc_type = 'SKIP'
                        elif 'giấy rút' in type_text:
                            doc_type = 'GRDT'
                        elif 'ủy nhiệm' in type_text:
                            doc_type = 'UNC'
                        elif 'đề nghị' in type_text or 'tạm ứng' in type_text:
                            doc_type = 'TTTU'
                        has_print = bool(re.search(f'''\\bid=["\\\']pt1:r1:1:pc3:t1:{index}:cb12["\\\']''', row_html, re.I))
                        rows_by_index[index] = {
                            'index': index,
                            'number': number,
                            'type': doc_type,
                            'status': status,
                            'has_print': has_print,
                            'excluded': excluded }
                info['rows'] = (lambda .0 = None: [ rows_by_index[index] for index in .0 ])(sorted(rows_by_index))
                info['chung_tu'] = (lambda .0: [ (row['index'], row['number'], row['type']) for row in .0 if row['has_print'] ])(info['rows'])
                if not info['table_loaded'] and info['row_count']:
                    info['row_count'] = len(info['rows'])
        return info

    parse_detail = None(parse_detail)
    
    def _attachment_pairs(attachments = None):
        return (lambda .0: [ (f'''pt1:r1:1:pc1:gnTl:{i}:dc_it2''', path) for i, path in .0 ])(enumerate(attachments))

    _attachment_pairs = None(_attachment_pairs)
    
    def click_print(self, ct_idx = None, ct_rows = None, attachments = None, initial_action = {
        'ct_idx': 'int',
        'ct_rows': 'int',
        'attachments': 'list[str]',
        'initial_action': 'bool',
        'return': 'tuple[Optional[str], Optional[str]]' }):
        '''Bấm nút In với đúng table state quan sát trong HAR.'''
        deltas = None
        if initial_action:
            components = []
            if attachments:
                components.append(f'''pt1:r1:1:pc1:gnTl={{viewportSize={len(attachments) + 1},rows={len(attachments)}}}''')
            components.append(f'''pt1:r1:1:pc3:t1={{viewportSize={ct_rows + 1},rows={ct_rows}}}''')
            components.append('pt1:r1:1:pc4:t3={viewportSize=5,rows=4}')
            deltas = '{' + ','.join(components) + '}'
        ev = f'''pt1:r1:1:pc3:t1:{ct_idx}:cb12'''
        xml = self._post_event(self._attachment_pairs(attachments), ev, deltas, 'pt1:r1:1:pc3', **('deltas', 'process'))
        if not re.search("_dialogURL\\\\?'?:\\\\?'([^']+)'", xml):
            pass
        m = re.search("_dialogURL':'([^']+)'", xml)
        if not m:
            mr = re.search('<redirect>([\\s\\S]*?)</redirect>', xml)
            if mr:
                import html as _html
                url = urljoin(self.base_url + '/', _html.unescape(mr.group(1).strip()))
                pid = None
                return (url, pid)
            import html as _html
            frags = ''.join(re.findall('<!\\[CDATA\\[([\\s\\S]*?)\\]\\]>', xml))
            msg = re.sub('<[^>]+>', ' ', frags)
            msg = _html.unescape(re.sub('\\s+', ' ', msg)).strip()
            self._log(f'''  [!] cb12 không trả dialogURL. Server nói: {msg[:180]}''')
            return (None, None)
        url = None(self.base_url, m.group(1))
        pid = re.search("AdfRichPopup\\('(\\w+)'", xml)
        return (url, pid.group(1) if pid else None)

    
    def fetch_dialog_html(self = None, dialog_url = None):
        """GET dialog -> theo redirect/loopback cho tới khi được HTML chứng từ thật.

        HTML thật có dấu hiệu: 'jrcel' (bảng chi tiết JasperReports) hoặc tên chứng từ.
        """
        import html as _html
        
        def is_real(doc = None):
            up = _html.unescape(doc[:400000]).upper()
            if not 'JRCEL' in up and 'GIẤY RÚT DỰ TOÁN' in up and 'GIẤY RÚT VỐN' in up and 'GIẤY ĐỀ NGHỊ THANH TOÁN VỐN' in up and 'ỦY NHIỆM CHI' in up:
                pass
            return 'MÃ SỐ HỒ SƠ' in up

        url = dialog_url
        html = ''
        for attempt in range(4):
            
            try:
                r = self.s.get(url, 90, VERIFY_SSL, {
                    'Referer': self._page_referer }, **('timeout', 'verify', 'headers'))
                html = r.text
            finally:
                pass
            except Exception:
                e = None
                
                try:
                    self._log(f'''[!] fetch_dialog lỗi: {str(e).splitlines()[0]}''')
                finally:
                    e = None
                    del e
                    return None
                    e = None
                    del e
                    if is_real(html):
                        return html
                    mr = None.search('<redirect>([\\s\\S]*?)</redirect>', html)
                    if not re.search('"_afrLoop",\\s*"(\\d+)"', html):
                        pass
                    ml = re.search('_afrLoop=(\\d+)', html)
                    if mr:
                        url = urljoin(self.base_url + '/', _html.unescape(mr.group(1).strip()))
                        continue
                    if ml and '_afrLoop=' not in url.split('?')[-1]:
                        sep = '&' if '?' in url else '?'
                        url = f'''{url}{sep}_afrLoop={ml.group(1)}&_afrWindowMode=1&_afrWindowId=null'''
                        continue
                continue
                return None



    
    def close_print_popup(self, source_event, popup_id = None, ct_rows = None, attachments = None, initial_action = {
        'source_event': 'str',
        'popup_id': 'Optional[str]',
        'ct_rows': 'int',
        'attachments': 'list[str]',
        'initial_action': 'bool',
        'return': 'None' }):
        '''Đóng popup in: return-event rồi popupRemove (giống HAR #165/#166).'''
        
        try:
            pairs = self._attachment_pairs(attachments)
            deltas = None
            if initial_action:
                components = []
                if attachments:
                    components.append(f'''pt1:r1:1:pc1:gnTl={{viewportSize={len(attachments) + 1}}}''')
                components.append(f'''pt1:r1:1:pc3:t1={{viewportSize={ct_rows + 1}}}''')
                components.append('pt1:r1:1:pc4:t3={viewportSize=5}')
                deltas = '{' + ','.join(components) + '}'
            self._post_event(pairs, source_event, _RETURN_PAYLOAD, source_event, deltas, **('payload', 'process', 'deltas'))
            if popup_id:
                payload = f'''<m xmlns="http://oracle.com/richClient/comm"><k v="popupId"><s>{popup_id}</s></k><k v="suppressMessageClear"><s>true</s></k><k v="type"><s>popupRemove</s></k></m>'''
                self._post_event(pairs, 'afr::DlgSrvPopupCtnr', payload, 'afr::DlgSrvPopupCtnr', **('payload', 'process'))
        finally:
            pass
        except Exception:
            e = None
            
            try:
                self._log(f'''  ⚠ Đóng popup lỗi: {str(e).splitlines()[0]}''')
            finally:
                e = None
                del e
            e = None
            del e
            return None



    
    def close_detail(self = None, attachments = None):
        '''Quay lại danh sách (event cb10) — kèm field đính kèm như browser.'''
        
        try:
            xml = self._post_event(self._attachment_pairs(attachments), 'pt1:r1:1:cb10', 'pt1:r1', 'pt1:r1', **('render', 'process'))
            if not self._page_from_response(xml):
                pass
            rendered_page = 1
            self._current_page = rendered_page
            self._set_pair(self._form_pairs, 'pt1:r1:0:j_id__ctru213pc2', str(rendered_page))
            self._last_list_xml = xml
        finally:
            return None
            except Exception:
                e = None
                
                try:
                    self._log(f'''  ⚠ Quay lại lỗi: {str(e).splitlines()[0]}''')
                finally:
                    e = None
                    del e
                    return None
                    e = None
                    del e
                    return None



    
    def _close_detail_and_restore(self = None, attachments = None, target_page = None):
        if self.close_detail(attachments) is None:
            raise RuntimeError('Không đóng được trang chi tiết hồ sơ')
        if not self._restore_page(target_page):
            raise RuntimeError(f'''Không thể khôi phục trang kết quả {target_page}''')

    
    def count_pages(self = None, from_date = None, to_date = None):
        '''Trả `(tổng bản ghi, tổng trang)` bằng một search độc lập.'''
        if not self.open_search():
            return (0, 0)
        rows = None.search(from_date, to_date)
        if not self.total_records(getattr(self, '_last_search_xml', '')):
            pass
        total = len(rows)
        self._prepared_search = (from_date, to_date, rows, total)
        return (total, math.ceil(total / len(rows)) if rows else 0)

    
    def sync(self, from_date, to_date = None, force_resync = None, max_pages = None, start_page = (False, 0, 1, 0), end_page = {
        'from_date': 'datetime',
        'to_date': 'datetime',
        'force_resync': 'bool',
        'max_pages': 'int',
        'start_page': 'int',
        'end_page': 'int',
        'return': 'dict' }):
pass  # DECOMPILE FAILED: sync



def _parse_ngay(value = None):
    if not value:
        pass
    value = ''.strip()
    for fmt in ('%d/%m/%Y %H:%M', '%d/%m/%Y'):
        
        try:
            pass
        finally:
            return None
            except ValueError:
                continue
                continue
            continue
            return None



def _date_in_range(value = None, from_date = None, to_date = None):
    '''Khoảng ngày trên GUI bao gồm toàn bộ ngày kết thúc, không chỉ lúc 00:00.'''
    if value.date() <= value.date():
        return value.date() <= to_date.date()
    value.date() <= value.date()
    return value.date()

