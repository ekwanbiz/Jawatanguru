// Jana kod QR untuk alamat laman: qr/qr.png (2400 px, tahap H), qr/qr.svg,
// dan masukkan SVG itu ke dalam index.html (mod projektor). Imbas semula untuk sahkan.
// Penggunaan: node alat/qr.mjs https://nama-projek.vercel.app [index.html]
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire(import.meta.url);
const QRCode = require('qrcode'), jsQR = require('jsqr'), { PNG } = require('pngjs');
const url = process.argv[2], html = process.argv[3] || 'index.html';
if (!url || !/^https?:\/\//.test(url)) { console.error('Beri alamat penuh, contoh: node alat/qr.mjs https://pek-tugas-sekolah.vercel.app'); process.exit(1); }
fs.mkdirSync('qr', { recursive: true });
await QRCode.toFile('qr/qr.png', url, { errorCorrectionLevel: 'H', width: 2400, margin: 4 });
let svg = await QRCode.toString(url, { errorCorrectionLevel: 'H', type: 'svg', margin: 4 });
fs.writeFileSync('qr/qr.svg', svg);
const png = PNG.sync.read(fs.readFileSync('qr/qr.png'));
const dekod = jsQR(new Uint8ClampedArray(png.data), png.width, png.height);
if (!dekod || dekod.data !== url) { console.error('Imbasan semula GAGAL:', dekod && dekod.data); process.exit(1); }
console.log('QR disahkan:', dekod.data);
const host = url.replace(/^https?:\/\//, '').replace(/\/$/, '');
let s = fs.readFileSync(html, 'utf8');
svg = svg.trim().replace('<svg ', `<svg aria-label="Kod QR ke ${host}" role="img" `);
const n1 = (s.match(/<div class="qr-kad">[\s\S]*?<\/div>/) || []).length;
s = s.replace(/<div class="qr-kad">[\s\S]*?<\/div>/, `<div class="qr-kad">${svg}</div>`);
s = s.replace(/<p class="qr-url">[^<]*<\/p>/, `<p class="qr-url">${host}</p>`);
if (!n1) { console.error('Blok qr-kad tidak dijumpai dalam ' + html); process.exit(1); }
fs.writeFileSync(html, s);
console.log('index.html dikemas kini dengan QR dan alamat', host);
