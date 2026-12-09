// Tạo bản phát hành đã mã hóa: node tools/build-protected.js
// Cần: npm i javascript-obfuscator html-minifier-terser
const fs=require('fs'),path=require('path');
const Obf=require('javascript-obfuscator');const {minify}=require('html-minifier-terser');
const dir=path.join(__dirname,'..');
(async()=>{
  let html=fs.readFileSync(path.join(dir,'index.html'),'utf8');
  html=html.replace(/<script>([\s\S]*?)<\/script>/,(m,js)=>'<script>'+Obf.obfuscate(js,{
    compact:true,controlFlowFlattening:true,controlFlowFlatteningThreshold:0.5,stringArray:true,
    stringArrayEncoding:['base64'],stringArrayThreshold:0.8,splitStrings:true,splitStringsChunkLength:8,
    identifierNamesGenerator:'hexadecimal',selfDefending:true,debugProtection:true,debugProtectionInterval:2000,
    disableConsoleOutput:true,unicodeEscapeSequence:false}).getObfuscatedCode()+'<\/script>');
  html=await minify(html,{collapseWhitespace:true,removeComments:true,minifyCSS:true,minifyJS:false});
  const out=path.join(dir,'ke-khai-tai-san.html');fs.writeFileSync(out,html);
  console.log('Đã tạo',out,(html.length/1024).toFixed(0)+' KB');
})();
