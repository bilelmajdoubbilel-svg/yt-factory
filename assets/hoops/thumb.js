/* Thumbnails for the sports channels: the story's own people and things, cut out like stickers in front of a burst of
   light, with one to three big words. Data comes from the script's "thumbnail" block (see SPORTS.md, "Thumbnails").
   THUMB(canvas, {thumb, cast, theme}, host) draws 1080x1920 for a Short or 1280x720 for a long video. */
(function () {
'use strict';
const INK = '#120A24', W = 1080, H = 1920, CAM = [10, -908, 1.8];
const sheet = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
const rgb = h => { const n = parseInt(h.slice(1), 16); return [n >> 16, n >> 8 & 255, n & 255]; };
const mixc = (a, b, u) => { a = rgb(a); b = rgb(b); return `rgb(${a.map((v, i) => Math.round(v + (b[i] - v) * u))})`; };

function layer(data, host, bg, cam, items) {               // one picture from the cartoon engine, 1080x1920
  const [c] = sheet(W, H), words = [];
  HOOPS.init(c, { scenes: [{ type: 'sprite', id: 'thumb', start: 0, duration: 4, words, data: { shots: [{ bg, cam, items }] } }], captions: [], cast: data.cast, theme: data.theme }, host);
  HOOPS.draw(1); return c;
}
function flat(src, col) { const [c, q] = sheet(src.width, src.height); q.drawImage(src, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = col; q.fillRect(0, 0, c.width, c.height); return c; }
function sticker(q, src, place, rim, glow) {               // a white die-cut edge and a hard shadow
  const [out, o] = sheet(src.width, src.height), white = flat(src, '#fff');
  for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283; o.drawImage(white, Math.cos(a) * rim, Math.sin(a) * rim); }
  o.drawImage(src, 0, 0); const [sx, sy, sw, sh, x, y, w, h] = place, z = w / sw, dark = flat(out, 'rgba(6,2,20,.5)');
  q.save(); q.shadowColor = glow; q.shadowBlur = 90; q.drawImage(out, sx, sy, sw, sh, x, y, w, h); q.restore();
  q.drawImage(dark, sx, sy, sw, sh, x + 24 * z, y + 26 * z, w, h); q.drawImage(out, sx, sy, sw, sh, x, y, w, h);
}
function burst(q, w, h, x, y, c0, c1, place) {             // where the eye goes first: light behind the hero
  if (place) { q.save(); q.filter = 'blur(9px) saturate(1.15)'; const z = Math.max(w / W, h / H) * 1.06; q.drawImage(place, (w - W * z) / 2, (h - H * z) / 2, W * z, H * z); q.restore(); q.fillStyle = 'rgba(8,4,26,.16)'; q.fillRect(0, 0, w, h); }
  const R = Math.hypot(w, h) * .62, g = q.createRadialGradient(x, y, 0, x, y, R); g.addColorStop(0, mixc(c0, '#FFFFFF', .62)); g.addColorStop(.28, mixc(c0, '#FFFFFF', .14)); g.addColorStop(.7, c0); g.addColorStop(1, c1);
  q.save(); if (place) q.globalAlpha = .7; q.fillStyle = g; q.fillRect(0, 0, w, h); q.restore();
  q.save(); q.translate(x, y); for (let i = 0; i < 18; i++) { const a = i / 18 * 6.283 + .1; const r = q.createRadialGradient(0, 0, 60, 0, 0, R * 1.2); r.addColorStop(0, 'rgba(255,255,255,.34)'); r.addColorStop(1, 'rgba(255,255,255,.03)'); q.fillStyle = r; q.beginPath(); q.moveTo(0, 0); q.lineTo(Math.cos(a) * R * 2, Math.sin(a) * R * 2); q.lineTo(Math.cos(a + .17) * R * 2, Math.sin(a + .17) * R * 2); q.fill(); } q.restore();
  const v = q.createRadialGradient(w / 2, h / 2, Math.min(w, h) * .45, w / 2, h / 2, Math.hypot(w, h) * .56); v.addColorStop(0, 'rgba(4,0,16,0)'); v.addColorStop(1, 'rgba(4,0,16,.62)'); q.fillStyle = v; q.fillRect(0, 0, w, h);
}
function headline(q, lines, x, y, w, h, cols, turn) {      // each line as wide as the box, the whole block inside h
  const m = lines.map(([s]) => { q.font = '100px HoopsDisplay'; const a = q.measureText(s); return { w: a.width, up: a.actualBoundingBoxAscent, dn: a.actualBoundingBoxDescent > 8 ? a.actualBoundingBoxDescent : 0 }; });
  let px = m.map((a, i) => Math.min((lines[i][2] || 1) * w / a.w * 100, h * (lines.length < 2 ? 1.2 : .62))), gap = .2, tall = () => px.reduce((t, p, i) => t + p * m[i].up / 100, 0) + gap * Math.min(...px) * (px.length - 1), f = Math.min(1, h / tall()); px = px.map(p => p * f);
  q.save(); q.translate(x + w / 2, y + h / 2); q.rotate((turn ?? -3) * Math.PI / 180); let at = -tall() / 2; q.textAlign = 'center'; q.lineJoin = 'round';
  lines.forEach(([s, c], i) => {
    const p = px[i], base = at + p * m[i].up / 100, fill = cols[c] || c || '#fff', e = Math.max(10, p * .075); q.font = `${p}px HoopsDisplay`; q.strokeStyle = INK; q.lineWidth = p * .24 + 8;
    for (let d = e; d >= 0; d -= 3) q.strokeText(s, d * .5, base + d); q.fillStyle = mixc(fill, INK, .45); for (let d = e * .62; d > 0; d -= 2) q.fillText(s, 0, base + d); q.fillStyle = fill; q.fillText(s, 0, base);
    at = base + gap * Math.min(...px);
  });
  q.restore();
}
window.THUMB = function (canvas, data, host) {
  const t = data.thumb, th = { bg: '#4B2BB5', bg2: '#160A44', cap: '#FFD23A', ...data.theme }, w = canvas.width, h = canvas.height, tall = h > w, q = canvas.getContext('2d');
  const cols = { yellow: '#FFE81F', white: '#FFFFFF', red: '#FF3B3B', green: '#5BF08A', cap: th.cap }, own = t.colors || [];
  const c0 = own[0] || th.bg, c1 = own[1] || th.bg2, back = t.place ? layer(data, host, t.place, t.placeCam || [0, -640, .9], []) : null;
  const art = layer(data, host, 'none', t.cam || CAM, t.items || []), box = tall ? [0, 0, W, H, 0, 0, W, H] : [60, 740, 960, 1010, w - 690, 0, 690, 726];
  const words = t.words.map(l => Array.isArray(l) ? l : [l]);
  burst(q, w, h, tall ? 540 : w - 350, tall ? 1130 : 380, c0, c1, back);
  const say = () => tall ? headline(q, words, 70, t.top ?? 300, 940, t.size || 470, cols, t.turn) : headline(q, words, 40, 60, 600, 600, cols, t.turn);
  if (t.back) { const b = layer(data, host, 'none', t.cam || CAM, t.back); q.drawImage(b, ...box); }   // light and far things: no white edge
  sticker(q, art, box, 13, 'rgba(255,255,255,.5)'); say();
};
})();
