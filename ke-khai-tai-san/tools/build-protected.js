// Tạo bản phát hành đã mã hóa: node tools/build-protected.js
// Cần: npm i javascript-obfuscator html-minifier-terser
// Lớp 1: xáo trộn + mã hóa toàn bộ JavaScript.
// Lớp 2: nén cả trang (CSS, HTML, ảnh, JS) rồi mã hóa XOR + base64; trang chỉ còn 1 đoạn nạp đã xáo trộn.
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const Obf = require('javascript-obfuscator');
const { minify } = require('html-minifier-terser');
const dir = path.join(__dirname, '..');

const OPT = {
  compact: true, controlFlowFlattening: true, controlFlowFlatteningThreshold: 0.4,
  deadCodeInjection: true, deadCodeInjectionThreshold: 0.05,
  stringArray: true, stringArrayEncoding: ['rc4'], stringArrayThreshold: 1,
  stringArrayRotate: true, stringArrayShuffle: true, stringArrayWrappersCount: 2,
  splitStrings: true, splitStringsChunkLength: 12, transformObjectKeys: true,
  identifierNamesGenerator: 'hexadecimal', numbersToExpressions: true,
  selfDefending: true, debugProtection: true, debugProtectionInterval: 2000,
  disableConsoleOutput: true, unicodeEscapeSequence: false,
};

(async () => {
  let html = fs.readFileSync(path.join(dir, 'index.html'), 'utf8');
  const title = (html.match(/<title>([\s\S]*?)<\/title>/) || [, ''])[1];

  // Lớp 1
  html = html.replace(/<script>([\s\S]*?)<\/script>/, (m, js) =>
    '<script>' + Obf.obfuscate(js, OPT).getObfuscatedCode() + '<\/script>');
  html = await minify(html, { collapseWhitespace: true, removeComments: true, minifyCSS: true, minifyJS: false });

  // Lớp 2: lấy phần trong <head> (trừ meta/title) + <body>
  const head = html.match(/<head>([\s\S]*?)<\/head>/)[1].replace(/<meta[^>]*>|<title>[\s\S]*?<\/title>/g, '');
  const body = html.match(/<body>([\s\S]*)<\/body>/)[1];
  const key = crypto.randomBytes(32);
  const plain = Buffer.from(head + body, 'utf8');
  const enc = Buffer.alloc(plain.length);
  for (let i = 0; i < plain.length; i++) enc[i] = plain[i] ^ key[i % key.length] ^ (i * 7 & 255);
  const loaderSrc = `(function(){var k=[${[...key].join(',')}],b=atob(${JSON.stringify(enc.toString('base64'))}),u=new Uint8Array(b.length);
for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i)^k[i%k.length]^(i*7&255);
document.write(new TextDecoder('utf-8').decode(u));})();`;
  const loader = Obf.obfuscate(loaderSrc, Object.assign({}, OPT, { splitStrings: false, deadCodeInjection: false, debugProtection: false })).getObfuscatedCode();

  const out = `<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title></head><body><script>${loader}<\/script></body></html>`;
  const file = path.join(dir, 'ke-khai-tai-san.html');
  fs.writeFileSync(file, out);
  console.log('Đã tạo', file, (out.length / 1024).toFixed(0) + ' KB');
})();
