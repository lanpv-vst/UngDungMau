# Source Generated with Decompyle++
# File: edvc_intake.pyc (Python 3.9)

'''Kiểm tra hồ sơ chờ/đã tiếp nhận trên màn GNHSTiepNhanHoSo bằng requests.'''
from __future__ import annotations
import html as html_lib
import re
import time
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from typing import Optional
from urllib.parse import parse_qsl, quote, urlencode, urljoin, urlsplit, urlunsplit
from edvc_kiem_tra import document_from_parsed
from edvc_parser import classify_report_html, is_excluded_document_name, parse_grdt, parse_unc
from edvc_requests import BASE, UA, VERIFY_SSL
INTAKE_URL = BASE + '/backend/faces/GNHSTiepNhanHoSo'
HOME_URL = BASE + '/backend/faces/Home'
_ACTION = '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>action</s></k></m>'
_RETURN = '<m xmlns="http://oracle.com/richClient/comm"><k v="type"><s>return</s></k></m>'

class _PageScan(HTMLParser):
    """Quét form/input/select bất kể thứ tự thuộc tính hay ký tự '>' trong giá trị."""
    _SKIP_INPUT = {
        'submit',
        'button',
        'image',
        'file'}
    
    def __init__(self = None):
        super().__init__(True, **('convert_charrefs',))
        self.forms = []
        self.viewstate = ''
        self.inputs = []
        self.selects = { }
        self._select = None
        self._option = None

    
    def handle_starttag(self, tag, attrs):
        d = { }
        for key, value in attrs:
            if not key not in d or value:
                pass
            d[key] = ''
        if tag == 'form':
            self.forms.append(d)
        elif tag == 'input':
            name = d.get('name')
            if not name:
                return None
            if None == 'javax.faces.ViewState':
                self.viewstate = d.get('value', '')
                return None
            if None == 'org.apache.myfaces.trinidad.faces.FORM':
                return None
            if not None.get('type'):
                pass
            input_type = 'text'.lower()
            if input_type in self._SKIP_INPUT:
                return None
            if None in frozenset({'checkbox', 'radio'}) and 'checked' not in d:
                return None
            None.inputs.append((name, d.get('value', '')))
        elif tag == 'select':
            name = d.get('name')
            if name:
                self._select = name
                self.selects.setdefault(name, [])
            elif tag == 'option' and self._select:
                self._option = [
                    d.get('value'),
                    '',
                    'selected' in d]

    
    def handle_endtag(self, tag):
        if tag == 'select':
            self._select = None
        elif tag == 'option' and self._option is not None:
            (value, text, selected) = self._option
            self.selects[self._select].append((value if value is not None else text, text.strip(), selected))
            self._option = None

    
    def handle_data(self, data):
        if self._option is not None:
            self._option[1] += data

    __classcell__ = None


def _scan(raw = None):
    scan = _PageScan()
    if not raw:
        pass
    scan.feed('')
    return scan


def _form_controls(raw = None):
    scan = _scan(raw)
    pairs = list(scan.inputs)
    for name, options in scan.selects.items():
        if not options:
            continue
        selected = next((lambda .0: pass  # DECOMPILE FAILED: <genexpr>
)(options), options[0][0])
        pairs.append((name, selected))
    return (pairs, scan.selects)


class IntakeChecker:
    
    def __init__(self = None, db = None, log_fn = None, base_url = (None, None, BASE)):
        import requests as requests_lib
        self.s = requests_lib.Session()
        self.db = db
        if not log_fn:
            pass
        self.log = print
        if not base_url:
            pass
        self.base_url = BASE.rstrip('/')
        self.intake_url = self.base_url + '/backend/faces/GNHSTiepNhanHoSo'
        self.home_url = self.base_url + '/backend/faces/Home'
        self._stop = False
        self._ecid = None
        self.ctrl_state = ''
        self.home_ref = ''
        self.viewstate = ''
        self.post_url = self.intake_url
        self.referer = self.intake_url
        self.form_pairs = []
        self.prefix = 'j_id__ctru4:r1:0'
        self.list_rows = []
        self._base_url = ''
        self.open_error = 'Không mở được màn Giao nhận hồ sơ trực tuyến/Tiếp nhận'

    
    def _set_pair(pairs = None, name = None, value = staticmethod):
        pairs[:] = (lambda .0 = None: [ (key, old) for key, old in .0 if key != name ])(pairs)
        pairs.append((name, value))

    _set_pair = None(_set_pair)
    
    def _base_pairs(self = None):
        '''Form rút gọn không dc_it2 — đúng body HAR của In/return/popupRemove
        (HAR 311/373/392: chỉ ctru622pc2 + soc5).'''
        return (lambda .0: [ (key, value) for key, value in .0 if key.endswith(':dc_it2') ])(self.form_pairs)

    
    def _fragments(raw = None):
        if not raw:
            pass
        return ''.join(re.findall('<!\\[CDATA\\[([\\s\\S]*?)\\]\\]>', ''))

    _fragments = None(_fragments)
    
    def _capture_ecid(self = None, response = None):
        if not getattr(response, 'headers', None):
            pass
        headers = { }
        if not headers.get('X-ORACLE-DMS-ECID'):
            pass
        ecid = headers.get('Adf-Context-Id')
        if ecid:
            self._ecid = ecid

    
    def _post(self, pairs, event = None, payload = None, process = None, render = (_ACTION, None, None, None), deltas = {
        'return': 'str' }):
        data = list(pairs)
        data.extend((('org.apache.myfaces.trinidad.faces.FORM', getattr(self, 'form_id', 'f1')), ('javax.faces.ViewState', self.viewstate)))
        if render:
            data.append(('oracle.adf.view.rich.RENDER', render))
        if deltas:
            data.append(('oracle.adf.view.rich.DELTAS', deltas))
        if not process:
            pass
        data.extend((('event', event), ('event.' + event, payload), ('oracle.adf.view.rich.PROCESS', self.prefix)))
        response = self.s.post(self.post_url, data, 90, VERIFY_SSL, {
            'Referer': self.referer,
            'Accept': '*/*',
            'Accept-Language': 'vi-VN,vi;q=0.9',
            'Adf-Ads-Page-Id': '2',
            'Adf-Rich-Message': 'true',
            'Origin': self.base_url,
            'User-Agent': UA }, **('data', 'timeout', 'verify', 'headers'))
        response.raise_for_status()
        request = getattr(response, 'request', None)
        if not getattr(request, 'headers', { }):
            pass
        self._last_post_debug = {
            'url': getattr(request, 'url', self.post_url),
            'headers': dict({ }),
            'body': getattr(request, 'body', urlencode(data)) }
        self._capture_ecid(response)
        match = re.search('javax\\.faces\\.ViewState"[^>]*value="([^"]+)', response.text)
        if match:
            self.viewstate = match.group(1)
        return response.text

    
    def _base_with_state(self = None):
        '''URL GNHS theo đúng flow tham khảo: dùng ctrl-state lấy từ Home.'''
        return (f'''{self.intake_url}?_adf.ctrl-state={self.ctrl_state}''', self.home_ref)

    
    def login(self = None, username = None, password = None):
        '''Đăng nhập độc lập và giữ ctrl-state của Home.'''
        
        try:
            response = self.s.get(self.base_url + '/backend/faces/login', 60, VERIFY_SSL, **('timeout', 'verify'))
            if 'location.replace' in response.text:
                match = re.search('location\\.replace\\("([^"]+)"\\)', response.text)
                if match:
                    response = self.s.get(urljoin(self.base_url, match.group(1)), 60, VERIFY_SSL, **('timeout', 'verify'))
            ctrl_match = re.search('_adf\\.ctrl-state=([\\w-]+)', response.url)
            if not ctrl_match:
                self.open_error = 'Không đọc được ctrl-state trang login'
        finally:
            return False
            login_ctrl = ctrl_match.group(1)
            scan = _scan(response.text)
            if not scan.viewstate:
                self.open_error = 'Không đọc được ViewState trang login'
            return False
            data = {
                'r1:0:pt1:sf1:it1': username,
                'r1:0:pt1:sf1:it2': password,
                'org.apache.myfaces.trinidad.faces.FORM': 'f1',
                'javax.faces.ViewState': scan.viewstate,
                'event': 'r1:0:pt1:sf1:cbLogin',
                'event.r1:0:pt1:sf1:cbLogin': _ACTION,
                'oracle.adf.view.rich.PROCESS': 'r1' }
            response = self.s.post(f'''{self.home_url}?_adf.ctrl-state={login_ctrl}''', data, 90, VERIFY_SSL, {
                'Referer': response.url,
                'Adf-Ads-Page-Id': '1' }, **('data', 'timeout', 'verify', 'headers'))
            response.raise_for_status()
            home_path = urlsplit(response.url).path.rstrip('/').casefold()
            if home_path.endswith('/backend/faces/home') or 'sf1:it1' in response.text.casefold():
                self.open_error = 'Đăng nhập thất bại (sai tài khoản/mật khẩu?)'
            return False
            self.home_ref = response.url
            ctrl = re.search('_adf\\.ctrl-state=([\\w-]+)', self.home_ref)
            if ctrl and 'location.replace' in response.text:
                match = re.search('location\\.replace\\("([^"]+)"\\)', response.text)
                if match:
                    response = self.s.get(urljoin(self.base_url, match.group(1)), 60, VERIFY_SSL, **('timeout', 'verify'))
                    self.home_ref = response.url
                    ctrl = re.search('_adf\\.ctrl-state=([\\w-]+)', self.home_ref)
            self.ctrl_state = ctrl.group(1) if ctrl else login_ctrl
            return True
            except Exception:
                exc = None
                
                try:
                    self.open_error = f'''Lỗi đăng nhập tiếp nhận: {str(exc).splitlines()[0]}'''
                finally:
                    exc = None
                    del exc
                    return False
                    exc = None
                    del exc
                    return None



    
    def _fetch_base(self = None):
        '''GET base (ctrl-state, không _afrLoop). Trả (loop, raw, url).

        Response có thể là loopback sinh _afrLoop, hoặc thẳng trang thật —
        caller phải kiểm tra form trước khi quyết định.'''
        base = f'''{self.intake_url}?_adf.ctrl-state={self.ctrl_state}'''
        
        try:
            response = self.s.get(base, 90, VERIFY_SSL, {
                'Referer': self.home_ref,
                'Accept-Encoding': 'gzip, deflate' }, **('timeout', 'verify', 'headers'))
            response.raise_for_status()
        finally:
            pass
        except Exception:
            exc = None
            
            try:
                self.log(f'''  [!] Lỗi GET màn tiếp nhận: {str(exc).splitlines()[0]}''')
            finally:
                exc = None
                del exc
                return (None, '', '')
                exc = None
                del exc
                raw = response.text
                url = response.url
                if not re.search('"_afrLoop"\\s*,\\s*"(\\d+)"', raw):
                    pass
                match = re.search('_afrLoop=(\\d+)', raw)
                return (match.group(1) if match else None, raw, url)



    
    def _page_has_form(raw = None):
        scan = _scan(raw)
        form = next((lambda .0: pass  # DECOMPILE FAILED: <genexpr>
)(scan.forms), None)
        if form:
            pass
        return bool(scan.viewstate)

    _page_has_form = None(_page_has_form)
    
    def _adopt_page(self = None, raw = None, current_url = None):
        scan = _scan(raw)
        form = next((lambda .0: pass  # DECOMPILE FAILED: <genexpr>
)(scan.forms), None)
        self.viewstate = scan.viewstate
        if not form.get('id') and form.get('name'):
            pass
        self.form_id = 'f1'
        self.post_url = urljoin(self.base_url + '/', html_lib.unescape(form.get('action', '')))
        self.referer = current_url
        (self.form_pairs, selects) = _form_controls(raw)
        page_select = next((lambda .0: pass  # DECOMPILE FAILED: <genexpr>
)(selects.items()), '')
        if not page_select:
            raise RuntimeError('Không tìm thấy lựa chọn hiển thị 1000 dòng')
        self.page_select = page_select
        self.page_value = next((lambda .0: pass  # DECOMPILE FAILED: <genexpr>
)(selects[page_select]))
        prefix_match = re.match('(.+):soc5$', page_select)
        if prefix_match:
            self.prefix = prefix_match.group(1)

    
    def open(self = None):
        '''GET base -> nếu là loopback thì theo _afrLoop; nếu response đã là
        trang thật (form + ViewState) thì dùng luôn; trang thiếu form thì thử lại.'''
        if not self.ctrl_state:
            self.open_error = 'Chưa đăng nhập phiên Check HS chờ/đã tiếp nhận'
            return False
        base = f'''{None.intake_url}?_adf.ctrl-state={self.ctrl_state}'''
        self._base_url = base
        
        def fail(raw = None, url = None):
            dump_path = Path(__file__).with_name('edvc_intake_open_debug.html')
            
            try:
                if not raw:
                    pass
                dump_path.write_text('', 'utf-8', **('encoding',))
            finally:
                pass
            except OSError:
                dump_path = None
            if not raw:
                pass

            scan = _scan('')
            self.open_error = f'''Không đọc được form ADF màn tiếp nhận (url={url[:120]}, len={len(raw)}, form={len(scan.forms)}, viewstate={'có' if scan.viewstate else 'không'}, soc5={'có' if 'soc5' in raw else 'không'})'''
            self.log(f'''[!] {self.open_error}''')
            if dump_path:
                self.log(f'''[!] Đã lưu trang phản hồi để đối chiếu: {dump_path}''')
            return False

        (loop, raw, current_url) = self._fetch_base()
        if raw and 'faces/login' in current_url:
            self.open_error = 'Màn tiếp nhận trả về trang đăng nhập; bấm [Đăng nhập] lại'
            self.log(f'''[!] {self.open_error}''')
            return False
        if None and self._page_has_form(raw):
            self._adopt_page(raw, current_url)
            return True
        for attempt in None(4):
            if not loop:
                if attempt:
                    time.sleep(0.4)
                (loop, raw, current_url) = self._fetch_base()
                if raw and 'faces/login' in current_url:
                    self.open_error = 'Màn tiếp nhận trả về trang đăng nhập; bấm [Đăng nhập] lại'
                    self.log(f'''[!] {self.open_error}''')
                    return False
                if None and self._page_has_form(raw):
                    self._adopt_page(raw, current_url)
                    return True
                if not None:
                    continue
            response = self.s.get(f'''{base}&_afrLoop={loop}''', 90, VERIFY_SSL, {
                'Referer': self.home_ref,
                'Accept-Encoding': 'gzip, deflate' }, **('timeout', 'verify', 'headers'))
            response.raise_for_status()
            raw = response.text
            current_url = response.url
            if 'faces/login' in current_url:
                self.open_error = 'Màn tiếp nhận trả về trang đăng nhập; bấm [Đăng nhập] lại'
                self.log(f'''[!] {self.open_error}''')
                return False
            if None._page_has_form(raw):
                self._adopt_page(raw, current_url)
                return True
            match = None.search('"_afrLoop"\\s*,\\s*"(\\d+)"', raw)
            loop = match.group(1) if match else None
            time.sleep(0.4)
        return fail(raw, current_url)

    
    def parse_profiles(raw = None):
        rows = []
        if not raw:
            pass
        for tr in re.finditer('<tr\\b([^>]*)>([\\s\\S]*?)</tr>', '', re.I):
            (attrs, body) = tr.groups()
            profile_match = re.search('H\\d{2}_\\d{7}_\\d{10}', body)
            event_match = re.search('\\bid=["\\\']([^"\\\']*:pc1:t7:(\\d+):j_id__ctru578pc2)["\\\']', body, re.I)
            if not profile_match or event_match:
                continue
            index = int(event_match.group(2))
            status_match = re.search(f'''\\bid=["\\\'][^"\\\']*:pc1:t7:{index}:cb51["\\\'][^>]*(?:title|alt)=["\\\']([^"\\\']+)''', raw, re.I)
            date_match = re.search('\\d{2}/\\d{2}/\\d{4}\\s+\\d{2}:\\d{2}', html_lib.unescape(body))
            rows.append({
                'index': index,
                'event': event_match.group(1),
                'profile_id': profile_match.group(0),
                'status': html_lib.unescape(status_match.group(1)).strip() if status_match else '',
                'sent_at': date_match.group(0) if date_match else '' })
        return sorted(rows, (lambda row: row['index']), **('key',))

    parse_profiles = None(parse_profiles)
    
    def set_page_size_1000(self = None):
        '''POST valueChange soc5=1000 rồi GET lại trang với _afrLoop mới
        (đúng flow đã xác minh trên trình duyệt), sau đó parse danh sách hồ sơ.'''
        self._set_pair(self.form_pairs, self.page_select, self.page_value)
        payload = '<m xmlns="http://oracle.com/richClient/comm"><k v="autoSubmit"><b>1</b></k><k v="suppressMessageShow"><s>true</s></k><k v="type"><s>valueChange</s></k></m>'
        self._post(self.form_pairs, self.page_select, payload, self.page_select, f'''{{{self.prefix}:pc1:t7={{viewportSize=26}}}}''', **('payload', 'process', 'deltas'))
        for attempt in range(4):
            (loop, raw, url) = self._fetch_base()
            if raw and 'faces/login' in url:
                raise RuntimeError('Phiên hết hạn sau khi đổi page size')
            if raw and self._page_has_form(raw):
                self._adopt_page(raw, url)
            if raw:
                rows = self.parse_profiles(raw)
                if rows or re.search('[\'\\"]rows[\'\\"]\\s*:\\s*1000', raw):
                    self.list_rows = rows
                    return rows
                if not None:
                    if attempt == 3:
                        pass
                    else:
                        time.sleep(0.4)
            response = self.s.get(f'''{self._base_url}&_afrLoop={loop}''', 90, VERIFY_SSL, {
                'Referer': self.referer,
                'Accept-Encoding': 'gzip, deflate' }, **('timeout', 'verify', 'headers'))
            response.raise_for_status()
            if 'faces/login' in response.url:
                raise RuntimeError('Phiên hết hạn sau khi đổi page size')
            if self._page_has_form(response.text):
                self._adopt_page(response.text, response.url)
            rows = self.parse_profiles(response.text)
            if rows or re.search('[\'\\"]rows[\'\\"]\\s*:\\s*1000', response.text):
                self.list_rows = rows
                return rows
            None.sleep(0.4)
        raise RuntimeError('Không tải được danh sách hồ sơ với page size 1000')

    
    def _fetch_profile_stream(self = None):
        stream = f'''{self.prefix}:t3,{self.prefix}:t1,{self.prefix}:gnTl'''
        separator = '&' if '?' in self.post_url else '?'
        url = self.post_url + separator + 'Adf-Rich-Message=true' + f'''&unique={int(time.time() * 1000)}'''
        if getattr(self, '_ecid', None):
            url += '&_afrECID=' + quote(self._ecid, '', **('safe',))
        url += '&oracle.adf.view.rich.STREAM=' + quote(stream, ':,', **('safe',)) + '&javax.faces.ViewState=' + quote(self.viewstate, '', **('safe',))
        response = self.s.get(url, 90, VERIFY_SSL, {
            'Referer': self.referer,
            'Cache-Control': 'no-cache' }, **('timeout', 'verify', 'headers'))
        response.raise_for_status()
        self._capture_ecid(response)
        return self._fragments(response.text)

    
    def parse_documents(raw = None, prefix = None):
        if not raw:
            pass
        attachments = re.findall(f'''\\bname=["\\\']({re.escape(prefix)}:gnTl:\\d+:dc_it2)["\\\'][^>]*\\bvalue=["\\\']([^"\\\']*)''', '', re.I)
        documents = []
        if not raw:
            pass
        for tr in re.finditer('<tr\\b[^>]*>([\\s\\S]*?)</tr>', '', re.I):
            body = tr.group(1)
            index_match = re.search(f'''{re.escape(prefix)}:t1:(\\d+):cl5''', body)
            if not index_match:
                continue
            index = int(index_match.group(1))
            
            def text(suffix = None):
                match = re.search(f'''<a\\b[^>]*\\bid=["\\\']{re.escape(prefix)}:t1:{index}:{suffix}["\\\'][^>]*>([\\s\\S]*?)</a>''', body, re.I)
                if match:
                    return html_lib.unescape(re.sub('<[^>]+>', '', match.group(1))).strip()

            event_match = re.search(f'''\\bid=["\\\']({re.escape(prefix)}:t1:{index}:cb12)["\\\']''', body, re.I)
            documents.append({
                'index': index,
                'name': text('cl5'),
                'number': text('cl8'),
                'status': text('cl4'),
                'print_event': event_match.group(1) if event_match else '' })
        return (sorted(documents, (lambda doc: doc['index']), **('key',)), attachments)

    parse_documents = None(parse_documents)
    
    def open_profile(self = None, row = None):
        count = len(self.list_rows)
        deltas = f'''{{{self.prefix}:pc1:t7={{viewportSize={count},rows={count},selectedRowKeys={row['index']}}},{self.prefix}:t3={{viewportSize=3}},{self.prefix}:gnTl={{viewportSize=4}}}}'''
        response = self._post(self.form_pairs, row['event'], f'''{self.prefix}:pc1''', self.prefix.rsplit(':0', 1)[0], deltas, **('process', 'render', 'deltas'))
        main = self._fragments(response)
        for attempt in range(4):
            stream = self._fetch_profile_stream()
            merged = main + stream
            (documents, attachments) = self.parse_documents(merged, self.prefix)
            if documents:
                return (documents, attachments)
            if None:
                if f'''{self.prefix}:t3''' in stream and f'''{self.prefix}:t1::dataW''' in stream or f'''{self.prefix}:gnTl''' in stream:
                    if not documents:
                        self.log('  [ ] Hồ sơ không có chứng từ nào.')
                    return (documents, attachments)
                if None < 3:
                    time.sleep(0.4)
                    continue
                    dump = self._dump_debug('edvc_intake_profile_debug.html', main + stream)
                    message = f'''Không tải được danh sách chứng từ hồ sơ {row['profile_id']} (main={len(main)}, stream={len(stream)})'''
                    if dump:
                        message += f''' — đã lưu debug: {dump}'''
        raise RuntimeError(message)

    
    def supported_document(name = None):
        if is_excluded_document_name(name):
            return False
        value = None.sub('\\s+', ' ', name).casefold()
        return None((lambda .0 = None: for label in .0:
label in value)(('giấy rút dự toán', 'ủy nhiệm chi', 'giấy rút vốn')))

    supported_document = None(supported_document)
    
    def _fetch_report(self = None, dialog_url = None):
        url = dialog_url
        self._report_page_url = url
        referer = self.referer
        for _ in range(4):
            response = self.s.get(url, 90, VERIFY_SSL, {
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
                'Accept-Language': 'vi-VN,vi;q=0.9',
                'Referer': referer,
                'Sec-Fetch-Dest': 'iframe',
                'Sec-Fetch-Mode': 'navigate',
                'Sec-Fetch-Site': 'same-origin',
                'Upgrade-Insecure-Requests': '1',
                'User-Agent': UA }, **('timeout', 'verify', 'headers'))
            response.raise_for_status()
            self._capture_ecid(response)
            self._report_page_url = response.url
            raw = response.text
            upper = html_lib.unescape(raw[:400000]).upper()
            if 'JRCEL' in upper and 'GIẤY RÚT' in upper or 'ỦY NHIỆM CHI' in upper:
                return raw
            if not None.search('"_afrLoop"\\s*,\\s*"(\\d+)"', raw):
                pass
            loop = re.search('_afrLoop=(\\d+)', raw)
            if not loop:
                pass
            elif '?' in url:
                pass
            
            separator = '?'
            referer = response.url
            url = f'''{url}{separator}_afrLoop={loop.group(1)}&_afrWindowMode=1&_afrWindowId=null'''

    
    def _close_report(self = None, event = None, popup_id = None, attachments = {
        'event': 'str',
        'popup_id': 'Optional[str]',
        'return': 'None' }):
        '''Return event (PROCESS=chính nút cb12, body rút gọn — HAR 373) rồi popupRemove.'''
        
        try:
            self._post(self._base_pairs(), event, _RETURN, event, **('payload', 'process'))
            if popup_id:
                payload = f'''<m xmlns="http://oracle.com/richClient/comm"><k v="popupId"><s>{popup_id}</s></k><k v="suppressMessageClear"><s>true</s></k><k v="type"><s>popupRemove</s></k></m>'''
                self._post(self._base_pairs(), 'afr::DlgSrvPopupCtnr', payload, 'afr::DlgSrvPopupCtnr', **('payload', 'process'))
        finally:
            pass
        except Exception:
            exc = None
            
            try:
                self.log(f'''  [!] Đóng popup tiếp nhận lỗi: {exc}''')
            finally:
                exc = None
                del exc
            exc = None
            del exc
            return None



    
    def _close_child_report(self = None, report_action = None, report_viewstate = None):
        """Đóng iframe report đúng 3 bước quan sát trong HAR (370/371/372):
        ctb1 (action, không PROCESS) -> event rỗng -> 'windowClosed' raw
        (text/plain, gửi về trang cha, server trả <noop/>)."""
        if not report_action or report_viewstate:
            return None
        base = [
            None,
            ('javax.faces.ViewState', report_viewstate)]
        child_headers = {
            'Referer': getattr(self, '_report_page_url', self.referer),
            'Adf-Rich-Message': 'true' }
        
        try:
            self._post_raw(report_action, base + [
                ('event', 'ctb1'),
                ('event.ctb1', _ACTION)], child_headers, **('headers_extra',))
            self._post_raw(report_action, base + [
                ('event', '')], child_headers, **('headers_extra',))
            self._post_raw(self.post_url, 'windowClosed', {
                'Referer': self.referer,
                'Content-Type': 'text/plain;charset=UTF-8' }, **('headers_extra',))
        finally:
            pass
        except Exception:
            exc = None
            
            try:
                self.log(f'''  [!] Đóng iframe report lỗi: {str(exc).splitlines()[0]}''')
            finally:
                exc = None
                del exc
            exc = None
            del exc
            return None



    
    def dialog_info(response = None):
        if not re.search('[\'\\"]_dialogURL[\'\\"]\\s*:\\s*[\'\\"]([^\'\\"]+)', response):
            pass
        dialog = re.search("_dialogURL\\\\?'?:\\\\?'([^']+)'", response)
        popup = re.search("AdfRichPopup\\('([^']+)'", response)
        return (dialog.group(1) if dialog else None, popup.group(1) if popup else None)

    dialog_info = None(dialog_info)
    
    def _post_raw(self = None, url = None, data = None, headers_extra = (None,)):
        if not headers_extra:
            pass
    # WARNING: Decompyle incomplete

    
    def _report_form_info(self = None, report = None):
        '''Lấy form action + ViewState của trang report (con) để đóng đúng protocol.'''
        scan = _scan(report)
        form = next((lambda .0: pass  # DECOMPILE FAILED: <genexpr>
)(scan.forms), None)
        if not form:
            return (None, '')
        action = None(self.base_url + '/', html_lib.unescape(form.get('action', '')))
        return (action, scan.viewstate)

    
    def _dump_debug(self = None, name = None, text = None):
        
        try:
            path = Path(__file__).with_name(name)
            if not text:
                pass
            path.write_text('', 'utf-8', **('encoding',))
        finally:
            return None
            except OSError:
                return None
            return None


    
    def parse_report(self, document = None, attachments = None, initial_action = None, document_count = {
        'document': 'dict',
        'initial_action': 'bool',
        'document_count': 'int',
        'return': 'Optional[dict]' }):
        event = document['print_event']
        if not document['number']:
            pass
        label = f'''dòng {document['index'] + 1}'''
        if not event:
            self.log(f'''  [!] {label}: dòng chứng từ không có nút In (cb12)''')
            return None
        if not None(self.list_rows):
            pass
        rows = 1
        t1_delta = f'''{{viewportSize={document_count},rows={document_count}}}''' if initial_action else f'''{{viewportSize={document_count}}}'''
        deltas = f'''{{{self.prefix}:pc1:t7={{viewportSize={rows},rows={rows}}},{self.prefix}:t3={{viewportSize=3}},{self.prefix}:t1={t1_delta}}}'''
        response = self._post(self._base_pairs(), event, self.prefix.rsplit(':', 1)[0], deltas, **('process', 'deltas'))
        (dialog_url, popup_id) = self.dialog_info(response)
        if not dialog_url:
            dump = self._dump_debug('edvc_intake_print_debug.html', response)
            debug = getattr(self, '_last_post_debug', { })
            request_dump = self._dump_debug('edvc_intake_print_request_debug.txt', 'URL: ' + str(debug.get('url', self.post_url)) + '\n' + 'HEADERS: ' + repr(debug.get('headers', { })) + '\n' + 'BODY: ' + str(debug.get('body', '')) + '\n')
            message = f'''  [!] {label}: In không trả dialogURL (len={len(response)})'''
            if dump:
                message += f''' — đã lưu: {dump}'''
            if request_dump:
                message += f'''; request: {request_dump}'''
            self.log(message)
            return None
        report_action = None
        report_vs = ''
        
        try:
            report = self._fetch_report(urljoin(self.base_url, dialog_url))
            if not report:
                self.log(f'''  [!] {label}: không tải được nội dung popup report''')
        finally:
            self._close_child_report(report_action, report_vs)
            self._close_report(event, popup_id, attachments)
            return None
            (report_action, report_vs) = self._report_form_info(report)
            if document['number'] and document['number'] not in report:
                self.log(f'''  [!] Report không thấy số {document['number']} — vẫn thử parse''')
            report_type = classify_report_html(report)
            if report_type in frozenset({'GRV', 'GRDT'}):
                data = parse_grdt(report, **('html',))
            elif report_type == 'UNC':
                data = parse_unc(report, **('html',))
            else:
                dump = self._dump_debug('edvc_intake_report_debug.html', report)
                if not report_type:
                    pass
                message = f'''  [!] {label}: loại report không nhận diện ({'rỗng'})'''
                if dump:
                    message += f''' — đã lưu: {dump}'''
                self.log(message)
            self._close_child_report(report_action, report_vs)
            self._close_report(event, popup_id, attachments)
            return None
            if data.get('loai_chung_tu') not in frozenset({'UNC', 'GRDT'}):
                self.log(f'''  [!] {label}: parser không đọc được chứng từ từ report''')
            self._close_child_report(report_action, report_vs)
            self._close_report(event, popup_id, attachments)
            return None
            self._close_child_report(report_action, report_vs)
            self._close_report(event, popup_id, attachments)
            return data
            self._close_child_report(report_action, report_vs)
            self._close_report(event, popup_id, attachments)
            return None


    
    def run(self = None, username = None, password = None):
        if username and password:
            self.log('[*] Đăng nhập phiên Check HS chờ/đã tiếp nhận...')
            if not self.login(username, password):
                raise RuntimeError(self.open_error)
            self.log('[✓] Đăng nhập Check HS thành công.')
        if not self.open():
            raise RuntimeError(self.open_error)
        profiles = self.set_page_size_1000()
        self.log(f'''[*] Tiếp nhận hồ sơ: {len(profiles)} hồ sơ (hiển thị 1000 dòng)''')
        waiting_profiles = sum((lambda .0: for profile in .0:
if not profile.get('status'):
passif 'chờ' in str('').casefold():
if not profile.get('status'):
pass'tiếp nhận' in str('').casefold())(profiles))
        received_profiles = sum((lambda .0: for profile in .0:
if not profile.get('status'):
pass'đã tiếp nhận' in str('').casefold())(profiles))
        records = []
        stats = {
            'profiles': len(profiles),
            'documents': 0,
            'checked': 0,
            'unsupported': 0,
            'errors': 0,
            'waiting_profiles': waiting_profiles,
            'received_profiles': received_profiles }
        for profile in profiles:
            if self._stop:
                stats['stopped'] = 1
                self.log('[*] Đã dừng Check HS tiếp nhận; giữ nguyên kết quả cảnh báo cũ.')
                return stats
            None.log(f'''\n── {profile['profile_id']} | {profile['status']}''')
            
            try:
                (documents, attachments) = self.open_profile(profile)
                excluded = (lambda .0: [ document for document in .0 if is_excluded_document_name(document['name']) ])(documents)
                if excluded:
                    self.log(f'''  [ ] Bỏ qua {len(excluded)} Bảng kê chứng từ thanh toán/tạm ứng.''')
                    documents = (lambda .0: [ document for document in .0 if is_excluded_document_name(document['name']) ])(documents)
                initial_action = True
                for document in documents:
                    stats['documents'] += 1
                    if not self.supported_document(document['name']):
                        stats['unsupported'] += 1
                        self.log(f'''  [ ] {document['number']}: bỏ qua {document['name']}''')
                        continue
                    data = self.parse_report(document, attachments, initial_action, len(documents))
                    initial_action = False
                    if not data:
                        stats['errors'] += 1
                        self.log(f'''  [!] {document['number']}: không parse được report''')
                        continue
                    data['ma_so_ho_so'] = profile['profile_id']
                    sent_at = None
                    
                    try:
                        sent_at = datetime.strptime(profile['sent_at'], '%d/%m/%Y %H:%M')
                    finally:
                        pass
                    except ValueError:
                        pass
                    if not sent_at:
                        pass

                    parsed_document = document_from_parsed(data, profile['profile_id'], datetime.now())
                    records.append({
                        'document': parsed_document,
                        'profile_status': profile['status'],
                        'document_status': document['status'],
                        'sent_at': profile['sent_at'] })
                    stats['checked'] += 1
                    self.log(f'''  [✓] {parsed_document.document_type} {parsed_document.number} ({len(parsed_document.details)} dòng)''')
            finally:
                continue
                except Exception:
                    exc = None
                    
                    try:
                        stats['errors'] += 1
                        self.log(f'''  [!] Lỗi hồ sơ: {str(exc).splitlines()[0]}''')
                    finally:
                        exc = None
                        del exc
                        continue
                        exc = None
                        del exc
                        continue
                        alerts = self.db.replace_intake_alerts(records)
                        stats['alerts'] = len(alerts)
                        self.log('\n=== KẾT QUẢ CHECK HS CHỜ/ĐÃ TIẾP NHẬN ===')
                        if not alerts:
                            self.log('Không phát hiện cảnh báo.')
                        for index, alert in enumerate(alerts, 1):
                            document = alert['document']
                            related = f''' | Liên quan: {alert['ChungTuLienQuan']}''' if alert['ChungTuLienQuan'] else ''
                            self.log(f'''{index}. Hồ sơ {document.profile_id} | {document.document_type} {document.number} | {alert['NoiDung']}{related}''')
                        self.log(f'''Tổng: {stats}''')
                        return stats




