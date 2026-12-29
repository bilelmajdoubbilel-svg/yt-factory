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
  HOOPS.bare = true; HOOPS.draw(1); return c;
}
function flat(src, col) { const [c, q] = sheet(src.width, src.height); q.drawImage(src, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = col; q.fillRect(0, 0, c.width, c.height); return c; }
function sticker(q, src, place, rim, glow) {               // a white die-cut edge and a hard shadow
  const [out, o] = sheet(src.width, src.height), white = flat(src, '#fff');
  for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283; o.drawImage(white, Math.cos(a) * rim, Math.sin(a) * rim); }
  o.drawImage(src, 0, 0); const [sx, sy, sw, sh, x, y, w, h] = place, z = w / sw, dark = flat(out, 'rgba(6,2,20,.5)');
  q.save(); q.shadowColor = glow; q.shadowBlur = 90; q.drawImage(out, sx, sy, sw, sh, x, y, w, h); q.restore();
  q.drawImage(dark, sx, sy, sw, sh, x + 24 * z, y + 26 * z, w, h); q.drawImage(out, sx, sy, sw, sh, x, y, w, h);
}
// one backdrop per drawing style, so the channels do not look like copies of each other
const rnd = n => { const v = Math.sin(n * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v); };
const poly = (q, pts, f) => { q.fillStyle = f; q.beginPath(); pts.forEach(([a, b], i) => i ? q.lineTo(a, b) : q.moveTo(a, b)); q.closePath(); q.fill(); };
const disc = (q, x, y, r, f, w) => { q.beginPath(); q.arc(x, y, r, 0, 6.3); if (w) { q.strokeStyle = f; q.lineWidth = w; q.stroke(); } else { q.fillStyle = f; q.fill(); } };
const BACK = {
  classic(q, w, h, x, y, R) { q.translate(x, y); for (let i = 0; i < 18; i++) { const a = i / 18 * 6.283 + .1, r = q.createRadialGradient(0, 0, 60, 0, 0, R * 1.2); r.addColorStop(0, 'rgba(255,255,255,.34)'); r.addColorStop(1, 'rgba(255,255,255,.03)'); poly(q, [[0, 0], [Math.cos(a) * R * 2, Math.sin(a) * R * 2], [Math.cos(a + .17) * R * 2, Math.sin(a + .17) * R * 2]], r); } },
  storybook(q, w, h, x, y, R, c0) { q.filter = 'blur(14px)'; for (let i = 0; i < 46; i++) { const a = rnd(i) * 6.283, d = R * (.25 + rnd(i + 50) * .9); q.globalAlpha = .1 + rnd(i + 9) * .16; disc(q, x + Math.cos(a) * d, y + Math.sin(a) * d, 60 + rnd(i + 70) * 190, i % 3 ? '#FFF6DC' : mixc(c0, '#FFFFFF', .5)); } },
  comic(q, w, h, x, y, R) { const g = 34; for (let j = 0; j * g * .87 < h + g; j++) for (let i = 0; i * g < w + g; i++) { const a = i * g + (j % 2 ? g / 2 : 0), b = j * g * .87, d = Math.hypot(a - x, b - y) / R; if (d > .3) disc(q, a, b, Math.min(g * .52, (d - .3) * g * .75), 'rgba(6,2,20,.42)'); } q.lineCap = 'butt'; for (let i = 0; i < 44; i++) { const a = i / 44 * 6.283 + rnd(i) * .1, r0 = R * (.62 + rnd(i + 5) * .2); poly(q, [[x + Math.cos(a) * r0, y + Math.sin(a) * r0], [x + Math.cos(a - .016) * R * 2, y + Math.sin(a - .016) * R * 2], [x + Math.cos(a + .016) * R * 2, y + Math.sin(a + .016) * R * 2]], 'rgba(255,255,255,.5)'); } },
  rubberhose(q, w, h, x, y, R, c0, c1) { for (let i = 7; i > 0; i--) disc(q, x, y, i * R * .17, i % 2 ? 'rgba(20,10,4,.2)' : 'rgba(255,240,200,.2)'); q.strokeStyle = 'rgba(255,246,220,.34)'; q.lineWidth = 5; q.beginPath(); q.moveTo(x, 0); q.lineTo(x, h); q.moveTo(0, y); q.lineTo(w, y); q.stroke(); q.globalCompositeOperation = 'multiply'; q.fillStyle = '#E9D3A2'; q.fillRect(0, 0, w, h); },
  papercut(q, w, h, x, y, R, c0, c1) { for (let i = 0; i < 5; i++) { const r = R * (1.12 - i * .2); q.shadowColor = 'rgba(4,10,40,.55)'; q.shadowBlur = 34; q.shadowOffsetY = 14; q.beginPath(); q.rect(-90, -90, w + 180, h + 180); for (let k = 40; k >= 0; k--) { const a = k / 40 * 6.283, d = r * (1 + .05 * Math.sin(a * 7 + i * 2) + .03 * Math.sin(a * 13 + i)); q[k === 40 ? 'moveTo' : 'lineTo'](x + Math.cos(a) * d, y + Math.sin(a) * d); } q.fillStyle = mixc(c1, c0, i / 4); q.fill('evenodd'); } },
  sticker(q, w, h, x, y, R, c0) { for (let i = 0; i < 26; i++) { const a = x + (rnd(i) - .5) * w * 1.3, b = y + (rnd(i + 40) - .6) * h * 1.1, r = 16 + rnd(i + 80) * 62; q.globalAlpha = .25 + rnd(i + 3) * .55; poly(q, Array.from({ length: 8 }, (_, k) => { const z = k % 2 ? r * .2 : r; return [a + Math.cos(k * .785) * z, b + Math.sin(k * .785) * z]; }), '#FFFFFF'); } q.globalAlpha = .16; for (let i = 0; i < 12; i++) disc(q, rnd(i + 200) * w, rnd(i + 220) * h, 40 + rnd(i + 240) * 110, '#FFE7B0'); },
  newspaper(q, w, h, x, y, R, c0) { q.save(); q.fillStyle = 'rgba(240,234,218,.93)'; q.fillRect(0, 0, w, h); q.fillStyle = 'rgba(20,17,15,.17)'; const col = w > h ? w / 5 : w / 3; for (let c = 0; c * col < w; c++) for (let j = 0; j * 26 < h; j++) if (rnd(c * 97 + (j >> 3)) > .12) q.fillRect(c * col + 18, j * 26, (col - 36) * (j % 8 === 7 ? .5 : 1), 11); q.restore(); poly(q, [[0, h * .5], [w, h * (w > h ? .22 : .38)], [w, h], [0, h]], c0); q.globalAlpha = .5; poly(q, [[0, h * .5 - 26], [w, h * (w > h ? .22 : .38) - 26], [w, h * (w > h ? .22 : .38) - 8], [0, h * .5 - 8]], '#14110F'); },
  geometric(q, w, h, x, y, R, c0, c1) { q.fillStyle = c0; q.fillRect(0, 0, w, h); disc(q, x, y, R * .5, mixc(c0, '#FFFFFF', .22)); disc(q, x, y, R * .34, mixc(c0, '#FFFFFF', .42)); poly(q, [[0, h], [0, h * .62], [w * .46, h]], mixc(c0, c1, .55)); poly(q, [[w, 0], [w, h * .3], [w * .52, 0]], mixc(c0, c1, .4)); q.fillStyle = mixc(c0, '#FFFFFF', .6); for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) disc(q, w * .06 + i * 34, h * .06 + j * 34, 7, mixc(c0, '#FFFFFF', .55)); },
  woodcut(q, w, h, x, y, R, c0, c1) { q.strokeStyle = 'rgba(20,10,4,.42)'; for (let i = 0; i < 150; i++) { const a = i / 150 * 6.283, r0 = R * (.3 + rnd(i) * .16); q.lineWidth = 2 + rnd(i + 9) * 9; q.beginPath(); q.moveTo(x + Math.cos(a) * r0, y + Math.sin(a) * r0); q.lineTo(x + Math.cos(a) * R * 2, y + Math.sin(a) * R * 2); q.stroke(); } const z = Math.min(w, h) / 8; q.globalAlpha = .2; for (let i = 0; i < w / z; i++) for (let j = 0; j < h / z; j++) if ((i + j) % 2) { q.fillStyle = '#140A04'; q.fillRect(i * z, j * z, z, z); } },
  clay(q, w, h, x, y, R, c0) { for (let i = 0; i < 15; i++) { const a = rnd(i) * 6.283, d = R * (.4 + rnd(i + 20) * .7), r = 70 + rnd(i + 30) * 130, X = x + Math.cos(a) * d, Y = y + Math.sin(a) * d, g = q.createRadialGradient(X - r * .35, Y - r * .4, r * .1, X, Y, r); g.addColorStop(0, mixc(c0, '#FFFFFF', .55)); g.addColorStop(1, mixc(c0, '#000000', .12)); q.shadowColor = 'rgba(0,0,0,.35)'; q.shadowBlur = 40; q.shadowOffsetY = 18; disc(q, X, Y, r, g); } },
  painted(q, w, h, x, y, R, c0, c1) { q.lineCap = 'round'; for (let i = 0; i < 90; i++) { const a = i / 90 * 6.283 * 2.2, r = R * (.32 + i / 90 * .9); q.globalAlpha = .1 + rnd(i) * .22; q.strokeStyle = i % 3 ? mixc(c0, '#FFFFFF', .45) : mixc(c1, c0, .3); q.lineWidth = 24 + rnd(i + 4) * 70; q.beginPath(); q.arc(x, y, r, a, a + .5 + rnd(i + 8) * .5); q.stroke(); } },
  tactical(q, w, h, x, y, R, c0) { q.strokeStyle = 'rgba(255,255,255,.12)'; q.lineWidth = 3; for (let i = 0; i < w; i += 90) { q.beginPath(); q.moveTo(i, 0); q.lineTo(i, h); q.stroke(); } for (let j = 0; j < h; j += 90) { q.beginPath(); q.moveTo(0, j); q.lineTo(w, j); q.stroke(); } for (const r of [.3, .46, .62]) disc(q, x, y, R * r, 'rgba(255,255,255,.3)', 6); q.strokeStyle = 'rgba(255,255,255,.36)'; q.lineWidth = 8; for (const a of [0, 1.571, 3.142, 4.712]) { q.beginPath(); q.moveTo(x + Math.cos(a) * R * .24, y + Math.sin(a) * R * .24); q.lineTo(x + Math.cos(a) * R * .7, y + Math.sin(a) * R * .7); q.stroke(); } },
  angular(q, w, h, x, y, R, c0, c1) { for (let i = 0; i < 13; i++) { const a = -.5, X = rnd(i) * w * 1.4 - w * .2, Y = rnd(i + 30) * h, l = 300 + rnd(i + 60) * 900, t = 30 + rnd(i + 90) * 130, dx = Math.cos(a) * l, dy = Math.sin(a) * l; q.globalAlpha = .22 + rnd(i + 7) * .4; poly(q, [[X, Y], [X + dx, Y + dy], [X + dx + t * .7, Y + dy + t], [X - t * .4, Y + t]], i % 3 ? mixc(c0, '#FFFFFF', .4) : c1); } },
  pixel(q, w, h, x, y, R, c0, c1) { const z = w > h ? 40 : 54; for (let i = 0; i * z < w; i++) for (let j = 0; j * z < h; j++) { const d = Math.hypot((i + .5) * z - x, (j + .5) * z - y) / R, k = Math.floor(d * 7 + rnd(i * 31 + j) * 1.1); q.fillStyle = k < 7 ? mixc(mixc(c0, '#FFFFFF', .5).replace(/rgb\((\d+), ?(\d+), ?(\d+)\)/, (_, a, b, c) => '#' + [a, b, c].map(v => (+v).toString(16).padStart(2, '0')).join('')), c1, k / 7) : c1; q.fillRect(i * z, j * z, z, z); } },
  tapestry(q, w, h, x, y, R, c0, c1) { for (let l = 0; l < 4; l++) { const base = h * (.42 + l * .15), pts = [[0, h]]; for (let i = 0; i <= 9; i++) pts.push([w * i / 9, base - (i % 2 ? 1 : .25) * (150 - l * 22) * (.6 + rnd(i + l * 11))]); pts.push([w, h]); q.globalAlpha = .55; poly(q, pts, mixc(c0, c1, .3 + l * .22)); } q.globalAlpha = 1; for (let i = 0; i < 60; i++) disc(q, rnd(i) * w, rnd(i + 70) * h, 2 + rnd(i + 140) * 7, 'rgba(255,190,90,.75)'); },
};
function burst(q, w, h, x, y, c0, c1, place) {             // where the eye goes first: light behind the hero
  if (place) { q.save(); q.filter = 'blur(9px) saturate(1.15)'; const z = Math.max(w / W, h / H) * 1.06; q.drawImage(place, (w - W * z) / 2, (h - H * z) / 2, W * z, H * z); q.restore(); q.fillStyle = 'rgba(8,4,26,.16)'; q.fillRect(0, 0, w, h); }
  const R = Math.hypot(w, h) * .62, g = q.createRadialGradient(x, y, 0, x, y, R); g.addColorStop(0, mixc(c0, '#FFFFFF', .62)); g.addColorStop(.28, mixc(c0, '#FFFFFF', .14)); g.addColorStop(.7, c0); g.addColorStop(1, c1);
  q.save(); if (place) q.globalAlpha = .7; q.fillStyle = g; q.fillRect(0, 0, w, h); q.restore();
  q.save(); (BACK[(window.HOOPS_LOOK || {}).name] || BACK.classic)(q, w, h, x, y, R, c0, c1); q.restore();
  const v = q.createRadialGradient(w / 2, h / 2, Math.min(w, h) * .45, w / 2, h / 2, Math.hypot(w, h) * .56); v.addColorStop(0, 'rgba(4,0,16,0)'); v.addColorStop(1, 'rgba(4,0,16,.62)'); q.fillStyle = v; q.fillRect(0, 0, w, h);
}
function headline(q, lines, x, y, w, h, cols, turn) {      // each line as wide as the box, the whole block inside h
  const m = lines.map(([s]) => { q.font = '100px HoopsDisplay'; const a = q.measureText(s); return { w: a.width, up: a.actualBoundingBoxAscent, dn: a.actualBoundingBoxDescent > 8 ? a.actualBoundingBoxDescent : 0 }; });
  let px = m.map((a, i) => Math.min((lines[i][2] || 1) * w / a.w * 100, h * (lines.length < 2 ? 1.2 : .62))), gap = .2, foot = i => i < px.length - 1 ? px[i] * m[i].dn / 100 * .8 : 0, tall = () => px.reduce((t, p, i) => t + p * m[i].up / 100 + foot(i), 0) + gap * Math.min(...px) * (px.length - 1), f = Math.min(1, h / tall()); px = px.map(p => p * f);
  q.save(); q.translate(x + w / 2, y + h / 2); q.rotate((turn ?? { comic: -5, geometric: 0, newspaper: -2, woodcut: 0, tactical: 0, pixel: 0, angular: -6, storybook: 2, clay: 3, sticker: 4, papercut: -2, tapestry: 0 }[(window.HOOPS_LOOK || {}).name] ?? -3) * Math.PI / 180); let at = -tall() / 2; q.textAlign = 'center'; q.lineJoin = 'round';
  const row = lines.map(([s, c], i) => { const p = px[i], base = at + p * m[i].up / 100; at = base + gap * Math.min(...px) + foot(i); return { s, p, base, fill: cols[c] || c || '#fff', e: Math.max(10, p * .075) }; });
  for (const { s, p, base, e } of row) { q.font = `${p}px HoopsDisplay`; q.strokeStyle = INK; q.lineWidth = p * .24 + 8; for (let d = e; d >= 0; d -= 3) q.strokeText(s, d * .5, base + d); }
  for (const { s, p, base, e, fill } of row) {               // letters after all the outlines, so no outline covers the foot of an L
    q.font = `${p}px HoopsDisplay`; q.fillStyle = mixc(fill, INK, .45); for (let d = e * .62; d > 0; d -= 2) q.fillText(s, 0, base + d); q.fillStyle = fill; q.fillText(s, 0, base);
  }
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
