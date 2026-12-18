/**
 * Máy chủ cấp phép (do TÁC GIẢ tự triển khai trong tài khoản Google của mình).
 * Thay cho cơ chế serial BIOS + file Excel trên ổ mạng của bản exe.
 *
 * Cách dùng:
 *  1) Tạo một Google Sheet, đổi tên tab thành "GiayPhep" với các cột:
 *       A: Mã máy (dạng XXXX-XXXX-XXXX-XXXX)   B: Tên người dùng   C: Hạn dùng (ngày, để trống = không hết hạn)
 *  2) Mở Extensions > Apps Script, dán đoạn mã này, đặt SHEET_ID bên dưới.
 *  3) Deploy > New deployment > Web app: Execute as = Me, Who has access = Anyone.
 *  4) Dán địa chỉ /exec vào ô "Địa chỉ máy chủ cấp phép" trong Cài đặt tiện ích.
 * Khi có người dùng mới: họ gửi "Mã máy" (hiện trong popup/cài đặt), bạn thêm một dòng vào tab GiayPhep.
 */
var SHEET_ID = 'DAN_ID_GOOGLE_SHEET_VAO_DAY';

function doGet(e) {
  var id = String((e && e.parameter && e.parameter.id) || '').trim().toUpperCase();
  var out = { licensed: false };
  if (id) {
    var rows = SpreadsheetApp.openById(SHEET_ID).getSheetByName('GiayPhep').getDataRange().getValues();
    for (var i = 1; i < rows.length; i++) {
      if (String(rows[i][0]).trim().toUpperCase() === id) {
        var hetHan = rows[i][2];
        if (hetHan instanceof Date && hetHan < new Date()) { out.message = 'Giấy phép đã hết hạn'; break; }
        out.licensed = true;
        out.until = hetHan instanceof Date ? Utilities.formatDate(hetHan, 'Asia/Ho_Chi_Minh', 'dd/MM/yyyy') : '';
        break;
      }
    }
    if (!out.licensed && !out.message) out.message = 'Mã máy chưa được cấp phép';
  }
  return ContentService.createTextOutput(JSON.stringify(out)).setMimeType(ContentService.MimeType.JSON);
}
