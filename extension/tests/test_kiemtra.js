const K = require('../lib/kiemtra.js'); const P = require('../lib/parser.js'); const fs = require('fs');
let fail = 0; const eq = (a, b, m) => { if (JSON.stringify(a) !== JSON.stringify(b)) { fail++; console.log('FAIL', m, JSON.stringify(a), '!=', JSON.stringify(b)); } else console.log('ok  ', m); };
const base = { taxId: '0101234567', recipient: 'Công ty A', account: '9523.4.1035430.0128', createdAt: '2026-08-01', formCode: '', formSymbol: '', commonDescription: 'x', bankTransfer: true, cashPayment: false, destinationAccount: '1', destinationBank: 'b', cashRecipient: '', taxBudgetItem: '', taxAmount: null, recipientAmount: null, chapter: '' };
const docs = [
  Object.assign({}, base, { number: '260801_1035430_001', documentType: 'GRDT', profileId: 'HS-01', total: '600,000', contractNumber: 'HD-01', contractTotal: '1,000,000', fiscalYear: '2026', officialBudget: true, actualPayment: true, details: [{ invoiceNumber: '00223', invoiceDate: '01/08/2026', description: 'Thanh toán thiết bị văn phòng', amount: 600000, budgetSource: '13', budgetItem: '6000', chapter: '' }] }),
  Object.assign({}, base, { number: '260802_1035430_002', documentType: 'UNC', profileId: 'HS-02', total: '600,000', contractNumber: 'HD-01', details: [{ invoiceNumber: '223', invoiceDate: '01/08/2026', description: 'Thanh toán thiết bị văn phòng', amount: 600000, budgetSource: '', budgetItem: '', chapter: '' }] }),
  Object.assign({}, base, { number: '260803_1035430_003', documentType: 'GRDT', profileId: 'HS-03', account: '9527.4.1035430.0128', recipient: 'Công ty B', taxId: '', total: '100,000', contractNumber: '', fiscalYear: '2025', officialBudget: true, actualPayment: true, details: [{ invoiceNumber: '', invoiceDate: '', description: 'Khoản chi không hợp lệ', amount: 100000, budgetSource: '13', budgetItem: '', chapter: '' }] }),
];
const today = new Date(2026, 7, 8);
const hits = K.checkDocument(docs[0], docs, today);
eq(hits.map((h) => h.criterion).sort(), ['description', 'invoice'], 'trùng hóa đơn + nội dung');
const s = K.summarizeContract('HD-01', '1,000,000', docs, []);
eq(s.state, 'EXCEEDED', 'vượt hợp đồng'); eq(s.cumulativePaid, 1200000, 'lũy kế');
const iss = K.validate(docs[2], new Set(['6000']), today, null);
eq(iss.some((i) => i.severity === 'ERROR'), true, 'có lỗi (9527 + nguồn 13)'); eq(iss.some((i) => i.code === 'ACCOUNT_SOURCE'), true, 'lỗi tài khoản-nguồn');
eq(K.validate(docs[0], new Set(['6000']), today, null).filter((i) => i.severity === 'ERROR').length, 0, 'HS-01 không lỗi');
const d = K.documentFromParsed(P.parseGrdt(fs.readFileSync(__dirname + '/fixtures/sample_grdt.html', 'utf8')), 'H26_1163753_0128300114');
eq(d.details.length, 2, 'doc từ parse'); eq(K.validate(d, new Set(['6000']), today, null).filter((i) => i.code === 'DETAIL_TOTAL').length, 0, 'tổng khớp');
eq(K.summarizeContract('X', '100', [{ contractNumber: 'X', total: '95', number: '260101_1_1', commonDescription: '', details: [] }], []).state, 'WARNING_90', 'cảnh báo 90%');
console.log(fail ? 'FAILED ' + fail : 'ALL OK'); process.exit(fail ? 1 : 0);
