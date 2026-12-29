/* Airball Archives look: a canvas cartoon engine. draw(t) is a pure function of time, so every render is identical.
   Script scene types (all numbers and labels come from the script JSON "data"):
   hook, tall, under, rise, fall, quote, choice, or the story's own (assets/hoops/stories/). World units: ground y = 0, a 7'1" player is 760 tall, rim at 1073. */
(function () {
'use strict';
// LK: the drawing style of the channel (assets/hoops/styles.js); empty = the first Airball Archives look
const LK = window.HOOPS_LOOK || {}, LW = LK.line ?? 1, darker = (h, f) => { const n = parseInt(h.length === 4 ? [...h.slice(1)].map(x => x + x).join('') : h.slice(1, 7), 16); return `rgb(${[n >> 16, n >> 8 & 255, n & 255].map(v => Math.round(v * f))})`; };
// the colour of the line around a filled shape: ink, one colour of the style, or ("auto") a darker tone of the shape itself
const edge = fill => !LK.edge ? INK : LK.edge === 'auto' ? (typeof fill === 'string' && fill[0] === '#' ? darker(fill, .5) : typeof fill === 'string' && fill.startsWith('rgb(') ? `rgb(${fill.match(/\d+/g).slice(0, 3).map(v => Math.round(v * .5))})` : INK) : LK.edge;
const W = 1080, H = 1920, INK = LK.ink || '#120A24';
// the frame: how big the picture is, where the camera looks in it, how much smaller things are drawn, and the caption line
const TALL = { w: W, h: H, cx: 540, cy: 760, z: 1, cap: { y: 1452, px: 104, max: 900 }, safe: [44, 1020, 214, 1390], big: 486 };
const WIDE = { w: 1920, h: 1080, cx: 960, cy: 500, z: .79, cap: { y: 1036, px: 60, max: 1500 }, safe: [60, 1860, 40, 960], big: 860 };
let F = TALL;
const C = { bg: '#4B2BB5', bg2: '#160A44', hi: '#FF8A1F', cream: '#FFF3E2', led: '#FFB23A', bad: '#FF4B4B', good: '#58E08A', skin: '#8A5232', skin2: '#6B3B22', wood: '#D98B43', cap: '#FFD23A', crowd: null };
let ctx, TL, G = {}, HOST = null;

// ---------- maths
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, u) => a + (b - a) * u;
const E = { io: u => u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2, out: u => 1 - Math.pow(1 - u, 4), in: u => u * u * u, lin: u => u,
  back: u => 1 + 2.4 * Math.pow(u - 1, 3) + 1.4 * Math.pow(u - 1, 2), sine: u => .5 - Math.cos(Math.PI * u) / 2 };
const pr = (t, a, d, e = 'io') => E[e](clamp((t - a) / d));
function kf(t, ks) {                       // [[time, value|[..], ease], ...]
  if (t <= ks[0][0]) return ks[0][1];
  for (let i = 1; i < ks.length; i++) if (t <= ks[i][0]) {
    const a = ks[i - 1], b = ks[i], u = E[b[2] || 'io']((t - a[0]) / Math.max(1e-6, b[0] - a[0]));
    return Array.isArray(a[1]) ? a[1].map((v, k) => mix(v, b[1][k], u)) : mix(a[1], b[1], u);
  }
  return ks[ks.length - 1][1];
}
const rnd = n => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
const rot = (x, y, a) => [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)];
const wob = (t, s) => Math.sin(t * 1.7 + s) * .6 + Math.sin(t * 2.9 + s * 2.3) * .4;

// ---------- drawing helpers
function capsule(ax, ay, ra, bx, by, rb) {
  const d = Math.hypot(bx - ax, by - ay) || 1e-3, a = Math.atan2(by - ay, bx - ax), k = Math.acos(clamp((ra - rb) / d, -1, 1));
  ctx.beginPath(); ctx.arc(ax, ay, ra, a + k, a - k + Math.PI * 2); ctx.arc(bx, by, rb, a - k, a + k); ctx.closePath();
}
function limb(pts, rs, fill, dark, ow = 8) {
  ow *= LW;
  for (let i = 0; i + 1 < pts.length; i++) { capsule(...pts[i], rs[i] + ow, ...pts[i + 1], rs[i + 1] + ow); ctx.fillStyle = edge(dark); ctx.fill(); }
  for (let i = 0; i + 1 < pts.length; i++) { capsule(...pts[i], rs[i], ...pts[i + 1], rs[i + 1]); ctx.fillStyle = dark; ctx.fill(); }
  for (let i = 0; i + 1 < pts.length; i++) { capsule(pts[i][0] - rs[i] * .22, pts[i][1] - rs[i] * .18, rs[i] * .74, pts[i + 1][0] - rs[i + 1] * .22, pts[i + 1][1] - rs[i + 1] * .18, rs[i + 1] * .74); ctx.fillStyle = fill; ctx.fill(); }
}
function ik(a, b, l1, l2, dir) {
  let dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy); const m = (l1 + l2) * .998;
  if (d > m) { b = [a[0] + dx / d * m, a[1] + dy / d * m]; dx = b[0] - a[0]; dy = b[1] - a[1]; d = m; }
  d = Math.max(d, Math.abs(l1 - l2) + 1);
  const k = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)) * dir, g = Math.atan2(dy, dx) + k;
  return [a, [a[0] + Math.cos(g) * l1, a[1] + Math.sin(g) * l1], b];
}
function path(d, fill, stroke, w) { const p = new Path2D(d); if (stroke) { ctx.lineWidth = stroke === INK ? w * LW : w; ctx.strokeStyle = stroke === INK && fill ? edge(fill) : stroke; ctx.lineJoin = ctx.lineCap = 'round'; if (w && (stroke !== INK || LW)) ctx.stroke(p); } if (fill) { ctx.fillStyle = fill; ctx.fill(p); } return p; }
function text(s, x, y, px, fill, o = {}) {
  ctx.font = `${px}px ${o.font || 'HoopsDisplay'}`; ctx.textAlign = o.align || 'center'; ctx.textBaseline = 'alphabetic'; ctx.lineJoin = 'round';
  if (o.sw !== 0) { ctx.lineWidth = o.sw || px * .2; ctx.strokeStyle = o.stroke || INK; ctx.strokeText(s, x, y); }
  ctx.fillStyle = fill; ctx.fillText(s, x, y);
}
function rr(x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }

function ball(x, y, r, a = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(a);
  ctx.beginPath(); ctx.arc(0, 0, r + r * .1, 0, 7); ctx.fillStyle = INK; ctx.fill();
  ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.fillStyle = '#F47B20'; ctx.fill(); ctx.save(); ctx.clip();
  ctx.strokeStyle = INK; ctx.lineWidth = r * .085; ctx.beginPath(); ctx.moveTo(0, -r); ctx.lineTo(0, r); ctx.moveTo(-r, r * .1); ctx.quadraticCurveTo(0, r * .34, r, r * .1);
  ctx.moveTo(-r * .8, -r); ctx.bezierCurveTo(-r * .3, -r * .4, -r * .3, r * .5, -r * .8, r); ctx.moveTo(r * .8, -r); ctx.bezierCurveTo(r * .3, -r * .4, r * .3, r * .5, r * .8, r); ctx.stroke(); ctx.restore();
  ctx.rotate(-a); const g = ctx.createRadialGradient(-r * .4, -r * .45, 0, -r * .4, -r * .45, r * 1.8);
  g.addColorStop(0, 'rgba(255,255,255,.5)'); g.addColorStop(.3, 'rgba(255,255,255,.06)'); g.addColorStop(.55, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.55)');
  ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.fillStyle = g; ctx.fill(); ctx.restore();
}

// ---------- LED board: 5x7 dots
const F57 = { '0': '01110100011000110001100011000101110', '1': '00100011000010000100001000010001110', '2': '01110100010000100010001000100011111', '3': '11111000100010000010000011000101110', '4': '00010001100101010010111110001000010', '5': '11111100001111000001000011000101110', '6': '00110010001000011110100011000101110', '7': '11111000010001000100010000100001000', '8': '01110100011000101110100011000101110', '9': '01110100011000101111000010001001100', '%': '11000110010001000100010001001100011', '/': '00000000010001000100010001000000000', '-': '00000000000000011111000000000000000', ':': '00000001000010000000001000010000000', ' ': '0'.repeat(35) };
function led(s, cx, cy, dot, col, glow = 1) {
  const n = s.length * 6 - 1, x0 = cx - n * dot / 2, y0 = cy - 3.5 * dot;
  for (const pass of [0, 1]) for (let i = 0; i < s.length; i++) for (let k = 0; k < 35; k++) {
    const on = F57[s[i]][k] === '1'; if (!on && pass === 0) { ctx.fillStyle = 'rgba(255,255,255,.05)'; } else if (on && pass === 1) { ctx.fillStyle = col; } else continue;
    const x = x0 + (i * 6 + k % 5 + .5) * dot, y = y0 + (Math.floor(k / 5) + .5) * dot;
    if (pass === 1 && glow) { ctx.globalAlpha = .22 * glow; ctx.beginPath(); ctx.arc(x, y, dot * .95, 0, 7); ctx.fill(); ctx.globalAlpha = 1; }
    ctx.beginPath(); ctx.arc(x, y, dot * .41, 0, 7); ctx.fill();
  }
}
function board(x, y, w, h, label, s, col, dot, glow = 1) {
  ctx.save(); ctx.translate(x, y);
  ctx.strokeStyle = INK; ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(-w * .32, -h / 2); ctx.lineTo(-w * .32, -h / 2 - 900); ctx.moveTo(w * .32, -h / 2); ctx.lineTo(w * .32, -h / 2 - 900); ctx.stroke();
  rr(-w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 34); ctx.fillStyle = INK; ctx.fill(); rr(-w / 2, -h / 2, w, h, 24); ctx.fillStyle = '#2A1B66'; ctx.fill();
  rr(-w / 2 + 18, -h / 2 + 18, w - 36, h - 36, 14); ctx.fillStyle = '#0B0620'; ctx.fill();
  if (label) text(label, 0, -h / 2 + 92, 58, C.cream, { sw: 0, font: 'HoopsText' });
  led(s, 0, label ? 34 : 0, dot, col, glow); ctx.restore();
}

// ---------- arena (pre-rendered once)
function build() {
  const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
  let [c, g] = mk(1500, 760);
  const cols = C.crowd || ['#2B1580', '#3A2098', '#24106E', '#4B2BB5', '#5A38C8', '#1D0C5C'];
  for (let r = 0; r < 13; r++) for (let i = -1; i < 40; i++) {
    const n = r * 97 + i, x = i * 40 + (r % 2) * 20 + rnd(n) * 12, y = 40 + r * 56 + rnd(n + 5) * 12, k = .75 + r * .035;
    const col = rnd(n + 9) > .93 ? '#C46A22' : cols[Math.floor(rnd(n + 3) * cols.length)];
    g.fillStyle = col; g.beginPath(); g.ellipse(x, y + 34 * k, 24 * k, 28 * k, 0, 0, 7); g.fill();
    g.fillStyle = ['#6B4334', '#8C5D45', '#54332A', '#A9775A'][Math.floor(rnd(n + 7) * 4)]; g.globalAlpha = .55; g.beginPath(); g.arc(x, y, 13 * k, 0, 7); g.fill(); g.globalAlpha = 1;
  }
  const [c2, g2] = mk(1500, 760); g2.filter = 'blur(5px)'; g2.drawImage(c, 0, 0); g2.filter = 'none';
  const sh = g2.createLinearGradient(0, 0, 0, 760); sh.addColorStop(0, 'rgba(14,6,48,.92)'); sh.addColorStop(.6, 'rgba(14,6,48,.35)'); sh.addColorStop(1, 'rgba(14,6,48,.55)'); g2.fillStyle = sh; g2.fillRect(0, 0, 1500, 760);
  G.crowd = c2;
  const [v, gv] = mk(F.w / 4, F.h / 4); const rg = F === WIDE ? gv.createRadialGradient(240, 125, 130, 240, 135, 330) : gv.createRadialGradient(W / 8, H / 9, 120, W / 8, H / 8, 330); rg.addColorStop(0, 'rgba(8,3,30,0)'); rg.addColorStop(1, 'rgba(8,3,30,.62)'); gv.fillStyle = rg; gv.fillRect(0, 0, F.w / 4, F.h / 4); G.vig = v;
}
function cam(x, y, z, r = 0) { ctx.setTransform(1, 0, 0, 1, 0, 0); z *= F.z; ctx.translate(F.cx, F.cy); ctx.rotate(r); ctx.scale(z, z); ctx.translate(-x, -y); G.cx = x; G.cy = y; G.z = z; }
function arena(t, o = {}) {
  const { cx, cy } = G;
  ctx.fillStyle = C.bg2; ctx.fillRect(cx - 3000, cy - 4000, 6000, 8000);
  const px = cx * .35, py = cy * .12;                          // the stands sit far away: slow parallax
  for (let k = -1; k <= 1; k++) ctx.drawImage(G.crowd, px + k * 1996 - 998, -170 - 1010 + py, 2000, 1013);
  ctx.fillStyle = '#0E0630'; ctx.fillRect(cx - 3000, -4000, 6000, 4000 - 1178 + py);
  if (o.flash) for (let i = 0; i < 26; i++) { const p = (t * 2.3 + rnd(i) * 7) % 1.6; if (p < .16) { const a = 1 - p / .16, x = px + (rnd(i + 40) - .5) * 1700, y = -230 - rnd(i + 80) * 800, g = ctx.createRadialGradient(x, y, 0, x, y, 90); g.addColorStop(0, `rgba(255,255,255,${a})`); g.addColorStop(.2, `rgba(220,215,255,${a * .5})`); g.addColorStop(1, 'rgba(220,215,255,0)'); ctx.fillStyle = g; ctx.fillRect(x - 90, y - 90, 180, 180); } }
  ctx.fillStyle = INK; ctx.fillRect(cx - 3000, -196, 6000, 40); ctx.fillStyle = C.hi; ctx.fillRect(cx - 3000, -190, 6000, 9);
  const fl = ctx.createLinearGradient(0, -160, 0, 900); fl.addColorStop(0, '#8E5426'); fl.addColorStop(.2, '#C67B38'); fl.addColorStop(1, '#7A4420'); ctx.fillStyle = fl; ctx.fillRect(cx - 3000, -160, 6000, 3000);
  ctx.strokeStyle = 'rgba(70,32,10,.32)'; ctx.lineWidth = 5; ctx.beginPath(); for (let i = -24; i <= 24; i++) { ctx.moveTo(280 + i * 90, -160); ctx.lineTo(280 + i * 330, 900); } ctx.stroke();
  ctx.strokeStyle = 'rgba(255,243,226,.82)'; ctx.lineWidth = 13; ctx.beginPath(); ctx.moveTo(cx - 3000, -112); ctx.lineTo(cx + 3000, -112); ctx.moveTo(78, -112); ctx.lineTo(118, 40); ctx.lineTo(330, 900); ctx.stroke();
  ctx.save(); ctx.globalCompositeOperation = 'screen';
  for (const [x, w, a] of [[-260, 260, .17], [260, 330, .22], [820, 260, .15], ...(F === WIDE ? [[-1420, 280, .13], [-840, 330, .19], [1420, 330, .19]] : [])]) { const g = ctx.createLinearGradient(0, -1700, 0, 120); g.addColorStop(0, `rgba(190,170,255,${a})`); g.addColorStop(1, 'rgba(190,170,255,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x - 30, -1800); ctx.lineTo(x + 30, -1800); ctx.lineTo(x + w, 160); ctx.lineTo(x - w, 160); ctx.fill(); }
  ctx.restore();
}
function shadow(x, y, w, a = .42) { ctx.fillStyle = `rgba(20,6,30,${a})`; ctx.beginPath(); ctx.ellipse(x, y, w, w * .17, 0, 0, 7); ctx.fill(); }

const RIM = [620, -1073];
function hoop(t, sw = -9, hit = -9, brk = 1e9) {       // sw: time of a swish, hit: time of a clank, brk: time the glass breaks
  const [x, y] = RIM, s = Math.max(0, t - hit), sh = hit > -5 && s < .7 ? Math.sin(s * 60) * 9 * Math.exp(-s * 6) : 0;
  ctx.save(); ctx.translate(x, y + sh);
  ctx.strokeStyle = INK; ctx.lineWidth = 46; ctx.beginPath(); ctx.moveTo(150, 0); ctx.lineTo(330, 60); ctx.lineTo(330, -y); ctx.stroke(); ctx.strokeStyle = '#3A2A86'; ctx.lineWidth = 26; ctx.stroke();
  if (t < brk) { path('M92,-250 L176,-292 L176,58 L92,30Z', '#EDE8FF', INK, 18); path('M108,-124 L156,-140 L156,-22 L108,-26Z', null, C.hi, 11); }
  else { path('M92,30 L92,-40 L112,-8 L128,-62 L144,6 L162,-30 L176,58Z', '#EDE8FF', INK, 14); path('M176,-292 L176,-196 L156,-232 L140,-212 L128,-268Z', '#EDE8FF', INK, 14); }
  ctx.strokeStyle = INK; ctx.lineWidth = 26; ctx.beginPath(); ctx.moveTo(66, 0); ctx.lineTo(110, 0); ctx.stroke();
  const k = t - sw, b = k > 0 && k < .9 ? Math.sin(k * 16) * Math.exp(-k * 4.5) : 0;
  ctx.beginPath(); ctx.ellipse(0, 0, 70, 17, 0, Math.PI, 0); ctx.strokeStyle = INK; ctx.lineWidth = 24; ctx.stroke(); ctx.strokeStyle = '#C93E12'; ctx.lineWidth = 12; ctx.stroke();
  ctx.strokeStyle = INK; for (const [lw, col] of [[11, INK], [5.5, '#fff']]) {
    ctx.lineWidth = lw; ctx.strokeStyle = col; ctx.beginPath(); const N = 7, L = 122 + b * 34;
    const pt = (i, v) => [(-66 + 132 * i / (N - 1)) * (1 - .42 * v + Math.max(0, b) * .5 * Math.sin(v * 3)), 6 + v * L + 12 * (1 - Math.pow(2 * i / (N - 1) - 1, 2)) * (1 - v)];
    for (let i = 0; i < N; i++) for (let r = 0; r < 4; r++) for (const d of [-1, 1]) if (i + d >= 0 && i + d < N && (i + r) % 2 === 0) { ctx.moveTo(...pt(i, r / 4)); ctx.lineTo(...pt(i + d, (r + 1) / 4)); }
    ctx.stroke(); }
  ctx.restore();
}
function rimFront(hit = -9, t = 0) { const s = Math.max(0, t - hit), sh = hit > -5 && s < .7 ? Math.sin(s * 60) * 9 * Math.exp(-s * 6) : 0; ctx.beginPath(); ctx.ellipse(RIM[0], RIM[1] + sh, 70, 17, 0, 0, Math.PI); ctx.strokeStyle = INK; ctx.lineWidth = 25; ctx.stroke(); ctx.strokeStyle = '#FF5A1F'; ctx.lineWidth = 13; ctx.stroke(); }

// ---------- the player
function face(o, t) {                       // local units: head about 150 tall, centre 0,0, 3/4 view facing right
  const sk = o.skin || C.skin, sd = o.skin2 || C.skin2, lk = o.look || [0, 0], bl = o.blush || 0;
  const blink = (t * .37 + .3 + (o.seed || 0) * .31) % 1 < .045 ? 1 : 0, lid = Math.max(o.lid ?? .12, blink);
  const bare = o.hat === 'bald' || o.hat === 'tuft';
  if (o.hair === 'afro' && !bare) path('M-66,18 C-104,-6 -104,-60 -76,-88 C-66,-126 -18,-142 14,-134 C54,-138 88,-108 90,-72 C104,-48 92,-20 72,-10Z', o.hairc || '#1B1018', INK, 15);
  path('M-54,-14 C-60,-66 -30,-86 8,-86 C48,-86 66,-58 64,-22 C70,-6 66,10 62,22 C60,58 38,80 8,80 C-26,80 -48,52 -52,18Z', sk, INK, 15);
  ctx.save(); ctx.clip(new Path2D('M-54,-14 C-60,-66 -30,-86 8,-86 C48,-86 66,-58 64,-22 C70,-6 66,10 62,22 C60,58 38,80 8,80 C-26,80 -48,52 -52,18Z'));
  path('M-70,-90 L-22,-90 C-40,-20 -34,50 4,90 L-70,90Z', sd); if (bl) for (const x of [-14, 50]) { const g = ctx.createRadialGradient(x, 26, 0, x, 26, 30); g.addColorStop(0, `rgba(255,70,60,${.75 * bl})`); g.addColorStop(1, 'rgba(255,70,60,0)'); ctx.fillStyle = g; ctx.fillRect(x - 30, -4, 60, 60); }
  ctx.restore();
  if (bare) path('M-24,-66 C-8,-78 18,-78 34,-70', null, 'rgba(255,255,255,.42)', 8);
  else if (o.hair === 'afro') path('M-60,8 C-72,-52 -44,-96 8,-96 C54,-96 74,-66 67,-36 C44,-58 -2,-62 -30,-50 C-40,-34 -38,-14 -42,6Z', o.hairc || '#1B1018');
  else path(o.hair === 'kid' ? 'M-62,-6 C-78,-84 -34,-112 14,-106 C62,-104 78,-70 66,-34 C40,-54 10,-58 -20,-50 C-30,-36 -34,-20 -36,-2Z' : 'M-58,2 C-70,-66 -46,-104 8,-104 C56,-104 74,-70 66,-38 C44,-60 -4,-62 -30,-50 C-36,-34 -36,-16 -38,2Z', o.hairc || '#1B1018', INK, 9);
  path('M-52,6 C-72,-4 -74,34 -50,34Z', sk, INK, 9);
  const ez = o.eye || 1, eyes = [[4, -10, 17 * ez, 20 * ez], [44 + (ez - 1) * 16, -10, 14 * ez, 19 * ez]];
  eyes.forEach(([x, y, rx, ry], i) => {
    ctx.beginPath(); ctx.ellipse(x, y, rx + 5, ry + 5, 0, 0, 7); ctx.fillStyle = INK; ctx.fill(); ctx.save(); ctx.beginPath(); ctx.ellipse(x, y, rx, ry, 0, 0, 7); ctx.fillStyle = '#FFFDF7'; ctx.fill(); ctx.clip();
    const X = x + lk[0] * rx * .48 + 1, Y = y + lk[1] * ry * .45; ctx.beginPath(); ctx.arc(X, Y, 9.5, 0, 7); ctx.fillStyle = '#2A140C'; ctx.fill(); ctx.beginPath(); ctx.arc(X - 3, Y - 4, 3.2, 0, 7); ctx.fillStyle = '#fff'; ctx.fill();
    if (lid > 0) { ctx.fillStyle = sd; ctx.fillRect(x - 30, y - 40, 60, 40 - ry + lid * ry * 2); ctx.fillStyle = INK; ctx.fillRect(x - 30, y - ry + lid * ry * 2 - 3, 60, 4.5); } ctx.restore();
  });
  const b = o.brow || 0, bi = o.browIn || 0; ctx.strokeStyle = '#1B1018'; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(-14, -38 - b * 10); ctx.quadraticCurveTo(4, -46 - b * 12, 20, -38 - b * 10 - bi * 9); ctx.moveTo(35, -38 - b * 10 - bi * 9); ctx.quadraticCurveTo(48, -46 - b * 12, 60, -37 - b * 10); ctx.stroke();
  path('M30,0 C40,14 42,22 30,24 C22,26 16,24 16,18', null, sd, 7);
  if (o.glasses === 2) { const b = ctx; b.lineWidth = 9; b.lineJoin = 'round'; b.strokeStyle = INK; b.fillStyle = '#C2322B'; b.beginPath(); b.moveTo(-62, -40); b.lineTo(84, -40); b.lineTo(84, 20); b.lineTo(-62, 20); b.closePath(); b.fill(); b.stroke(); b.beginPath(); b.moveTo(-62, -14); b.lineTo(-104, -34); b.lineTo(-92, 2); b.lineTo(-118, 26); b.lineTo(-62, 10); b.closePath(); b.fill(); b.stroke(); } else if (o.glasses) { ctx.lineWidth = 7; ctx.strokeStyle = INK; ctx.fillStyle = 'rgba(190,230,255,.28)'; ctx.beginPath(); ctx.roundRect(-22, -36, 48, 50, 18); ctx.moveTo(30, -18); ctx.roundRect(28, -36, 42, 50, 18); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-22, -14); ctx.lineTo(-52, -4); ctx.stroke(); }
  const m = o.mouth || 'flat', mx = 26, my = 48;
  if (o.stache !== false && o.hair !== 'kid') path(`M${mx - 26},${my - 11} C${mx - 10},${my - 19} ${mx + 12},${my - 19} ${mx + 26},${my - 11}`, null, '#1B1018', 7);
  if (m === 'smile') path(`M${mx - 28},${my} C${mx - 10},${my + 6} ${mx + 12},${my + 5} ${mx + 28},${my - 3} C${mx + 22},${my + 25} ${mx - 14},${my + 29} ${mx - 28},${my}Z`, '#FFFDF7', INK, 8);
  else if (m === 'open') { ctx.beginPath(); ctx.ellipse(mx, my + 8, 13, 16, 0, 0, 7); ctx.fillStyle = '#4A0F14'; ctx.fill(); ctx.lineWidth = 7; ctx.strokeStyle = INK; ctx.stroke(); }
  else if (m === 'scream') { const mp = path(`M${mx - 27},${my - 6} C${mx - 12},${my - 15} ${mx + 14},${my - 15} ${mx + 28},${my - 7} C${mx + 32},${my + 18} ${mx + 18},${my + 40} ${mx},${my + 40} C${mx - 20},${my + 40} ${mx - 32},${my + 18} ${mx - 27},${my - 6}Z`, '#4A0F14', INK, 9); ctx.save(); ctx.clip(mp); ctx.fillStyle = '#FFFDF7'; ctx.fillRect(mx - 30, my - 16, 62, 15); ctx.fillStyle = '#FF6B6B'; ctx.beginPath(); ctx.ellipse(mx, my + 38, 20, 15, 0, 0, 7); ctx.fill(); ctx.restore(); }
  else if (m === 'wobble') { const q = Math.sin(t * 22) * 2.5; path(`M${mx - 24},${my + 7} q8,${-9 + q} 16,0 t16,0 t16,${q}`, null, INK, 7.5); }
  else if (m === 'sad') path(`M${mx - 20},${my + 13} C${mx - 8},${my - 1} ${mx + 10},${my - 1} ${mx + 22},${my + 11}`, null, INK, 8);
  else path(`M${mx - 20},${my + 6} C${mx - 6},${my + 9} ${mx + 8},${my + 8} ${mx + 22},${my + 2}`, null, INK, 8);
  if (o.sweat) { const p = (t * .8) % 1, y = -64 + p * 92; ctx.globalAlpha = 1 - p * p; path(`M-44,${y} c-13,17 -10,28 0,28 c10,0 13,-11 0,-28Z`, '#BFE6FF', INK, 5); ctx.globalAlpha = 1; }
}
function player(p, t) {
  const s = p.s || 1, L = p.L || {}, c1 = p.c1 || '#FFF3E2', c2 = p.c2 || '#E9D5BC', tr = p.trim || C.hi, sk = p.skin || C.skin, sd = p.skin2 || C.skin2;
  ctx.save(); ctx.translate(p.x || 0, p.y || 0); ctx.scale((p.flip ? -1 : 1) * s, s);
  const breath = Math.sin(t * 2.4 + (p.seed || 0)) * 3, hip = [(p.hip || [0, 0])[0], -404 + (p.hip || [0, 0])[1]], a = (p.lean || 0) * Math.PI / 180;
  const sh = (() => { const q = rot(0, -208 + breath, a); return [hip[0] + q[0], hip[1] + q[1]]; })(), off = (x, y) => { const q = rot(x, y, a); return [sh[0] + q[0], sh[1] + q[1]]; };
  const fL = p.fN || [-52, 0], fR = p.fF || [46, -14], hN = p.hN || [-70, -330], hF = p.hF || [96, -340];
  const leg = (h, f, col, dk) => { const q = ik(h, [f[0], f[1] - 30], 187, 184, p.kd || -1); limb(q, [36, 28, 19], col, dk); capsule(q[2][0] + (q[1][0] - q[2][0]) * .5, q[2][1] + (q[1][1] - q[2][1]) * .5, 24, ...q[2], 20); ctx.fillStyle = '#fff'; ctx.fill(); path(`M${f[0] - 30},${f[1] - 40} C${f[0] - 34},${f[1] - 10} ${f[0] - 32},${f[1]} ${f[0] - 26},${f[1]} L${f[0] + 66},${f[1]} C${f[0] + 70},${f[1] - 24} ${f[0] + 40},${f[1] - 30} ${f[0] + 22},${f[1] - 46}Z`, '#2B2140', INK, 14); path(`M${f[0] - 27},${f[1] - 5} L${f[0] + 65},${f[1] - 5}`, null, '#fff', 8); return q; };
  const arm = (o, h, col, dk, d) => { const q = ik(o, h, 122, 116, d); limb(q, [28, 23, 17], col, dk); ctx.beginPath(); ctx.arc(q[2][0], q[2][1], 30, 0, 7); ctx.fillStyle = INK; ctx.fill(); ctx.beginPath(); ctx.arc(q[2][0], q[2][1], 22, 0, 7); ctx.fillStyle = col; ctx.fill(); return q; };
  arm(off(34, 16), hF, sd, sd, p.eF || p.ed || 1);
  if (p.ballBehind) ball(...p.ballBehind, 58, p.ba || 0);
  const lF = leg([hip[0] + 24, hip[1] + 8], fR, sd, sd), lN = leg([hip[0] - 20, hip[1] + 8], fL, sk, sd);
  // shorts follow the thighs
  for (const [q, col] of [[lF, c2], [lN, c1]]) { const m = [mix(q[0][0], q[1][0], .5), mix(q[0][1], q[1][1], .5)]; capsule(...q[0], 58, ...m, 54); ctx.fillStyle = INK; ctx.fill(); capsule(...q[0], 49, ...m, 45); ctx.fillStyle = col; ctx.fill(); }
  // torso
  ctx.save(); ctx.translate(...sh); ctx.rotate(a);
  const T = 'M-62,-8 C-70,60 -56,130 -60,226 L62,226 C66,130 72,60 64,-6 L40,-14 C34,20 -2,22 -12,-16Z';
  path('M-16,-60 L38,-60 L42,0 C24,16 0,14 -18,-2Z', sd, INK, 14); path(T, c1, INK, 17); ctx.save(); ctx.clip(new Path2D(T)); path('M30,-20 L80,-20 L80,230 L34,230 C52,140 52,60 30,-20Z', c2); if (p.stripes) for (let x = -58; x < 70; x += 30) { ctx.fillStyle = p.stripes; ctx.fillRect(x, -30, 14, 270); } path('M-14,-20 C-4,28 38,26 44,-16', null, tr, 15); path('M-64,216 L66,216', null, tr, 18); ctx.restore();
  if (p.chest) { ctx.save(); ctx.translate(4, 112); if (p.flip) ctx.scale(-1, 1); text(p.chest, 0, 0, p.chest.length > 6 ? 35 : p.chest.length > 4 ? 42 : 56, tr, { sw: 11, stroke: INK }); ctx.restore(); }
  if (p.num) { ctx.save(); ctx.translate(2, 146); if (p.flip) ctx.scale(-1, 1); text(p.num, 0, 0, 96, tr, { sw: 12, stroke: INK }); ctx.restore(); }
  ctx.translate(12, -96); ctx.rotate((p.hr || 0) * Math.PI / 180 - a * .6); ctx.scale(p.hs || 1, p.hs || 1); face(Object.assign({ skin: sk, skin2: sd, seed: p.seed }, p.f || {}), t); ctx.restore();
  if (p.ball) ball(...p.ball, 58, p.ba || 0);
  arm(off(-30, 20), hN, sk, sd, p.ed || 1);
  ctx.restore();
}
const hands = (x, y) => ({ hN: [x - 42, y + 30], hF: [x + 40, y + 28] });

// one free throw as keys: k = seconds from the start of the motion
function under(k) {                         // release at .95
  const hip = kf(k, [[0, [0, 0]], [.5, [-16, 112]], [.68, [-16, 116]], [.98, [4, 0], 'out'], [1.6, [0, 0]]]), lean = kf(k, [[0, 4], [.5, 26], [.68, 27], [1, -3, 'out'], [1.7, 0]]);
  const b = kf(k, [[0, [92, -372]], [.5, [30, -168]], [.68, [22, -160]], [.95, [176, -640], 'in'], [1.15, [160, -770], 'out'], [2.2, [120, -470]]]);
  return { hip, lean, b, rel: .95, kd: -1, fN: [-74, 0], fF: [66, -14] };
}
function over(k) {                          // release at .85
  const hip = kf(k, [[0, [0, 0]], [.4, [-8, 58]], [.85, [6, -6], 'out'], [1.5, [0, 0]]]), lean = kf(k, [[0, 4], [.4, 9], [.85, -2], [1.6, 0]]);
  const b = kf(k, [[0, [96, -480]], [.4, [92, -520]], [.85, [120, -836], 'io'], [1.05, [150, -826], 'out'], [2, [110, -500]]]);
  return { hip, lean, b, rel: .85, fN: [-50, 0], fF: [48, -14] };
}
function flight(k, a, b, d, h) { const u = clamp(k / d); return [mix(a[0], b[0], u), mix(a[1], b[1], u) - h * 4 * u * (1 - u)]; }
function burst(x, y, s, txt, col) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-.12); ctx.beginPath(); for (let i = 0; i < 22; i++) { const r = i % 2 ? 128 : 192 + rnd(i) * 40, a = i / 22 * 6.283; ctx.lineTo(Math.cos(a) * r * 1.25, Math.sin(a) * r * .8); } ctx.closePath(); ctx.fillStyle = col; ctx.strokeStyle = INK; ctx.lineWidth = 16; ctx.lineJoin = 'round'; ctx.stroke(); ctx.fill(); text(txt, 0, 34, 96, '#fff', { sw: 20 }); ctx.restore(); }

// ---------- scenes: (k = local time, d = duration, q = cue(word) -> local time)
const S = {
  hook(k, d, q, D) {
    const t2 = q('secret') - .12, t3 = q('And') - .06;
    if (k < t2) {
      const z = kf(k, [[0, 1.02], [.5, .92, 'out'], [t2, .86, 'lin']]); cam(20, mix(-820, -800, k), z, wob(k, 1) * .004); arena(k, { flash: 1 });
      board(20, -1210, 820, 400, 'POINTS', D.big || '100', C.led, 38, 1 + .5 * Math.sin(k * 9));
      for (let i = 0; i < 60; i++) { const y = -1700 + ((rnd(i) * 1700 + k * (240 + rnd(i + 3) * 200)) % 1750), x = -560 + rnd(i + 9) * 1160 + Math.sin(k * 3 + i) * 24; ctx.save(); ctx.translate(x, y); ctx.rotate(k * 4 + i); ctx.fillStyle = [C.hi, '#fff', '#8E6BFF', '#FFD23A'][i % 4]; ctx.fillRect(-11, -6, 22, 12 * Math.abs(Math.cos(k * 5 + i))); ctx.restore(); }
      shadow(10, 6, 170); const u = Math.sin(k * 7) * 16; player({ x: 0, num: '13', hN: [-168, -806 + u], hF: [196, -800 - u], ed: 1, eF: -1, hip: [0, Math.abs(u) * .5], hr: -5, f: { mouth: 'smile', brow: .7, look: [.2, -.3] } }, k);
    } else if (k < t3) {
      const u = k - t2; cam(20, -330, kf(u, [[0, 1.12], [t3 - t2, 1.24, 'lin']])); ctx.fillStyle = '#0A0424'; ctx.fillRect(-2000, -3000, 4000, 6000);
      const g = ctx.createRadialGradient(30, -260, 40, 30, -260, 640); g.addColorStop(0, '#FFB45E'); g.addColorStop(.45, '#B4480F'); g.addColorStop(1, 'rgba(10,4,36,0)'); ctx.fillStyle = g; ctx.globalAlpha = clamp(u * 7); ctx.fillRect(-2000, -3000, 4000, 6000); ctx.globalAlpha = 1;
      const m = under(.6); ctx.save(); G.sil = 1; ctx.filter = 'brightness(.13) saturate(.6)'; shadow(0, 6, 220, .9); player({ x: -10, hip: m.hip, lean: m.lean, ...hands(...m.b), fN: m.fN, fF: m.fF, f: { look: [.6, .2] } }, k); ctx.filter = 'none'; ctx.restore();
      ball(m.b[0] - 10, m.b[1], 58, k); const gl = .5 + .5 * Math.sin(k * 10); ctx.strokeStyle = `rgba(255,220,150,${.35 + gl * .5})`; ctx.lineWidth = 9; ctx.beginPath(); ctx.arc(m.b[0] - 10, m.b[1], 84 + gl * 10, 0, 7); ctx.stroke();
      const st = pr(u, .28, .16, 'out'); if (st > 0) { ctx.save(); ctx.translate(20, -800); ctx.rotate(-.1); ctx.scale(mix(2.4, 1, st), mix(2.4, 1, st)); ctx.globalAlpha = st; rr(-262, -78, 524, 156, 18); ctx.lineWidth = 15; ctx.strokeStyle = C.bad; ctx.stroke(); text('TOP SECRET', 0, 40, 110, C.bad, { sw: 0 }); ctx.restore(); }
    } else {
      const u = k - t3, e = d - t3, hide = pr(u, .45, .5); cam(30, kf(u, [[0, -640], [e, -676, 'lin']]), kf(u, [[0, 1.75], [e, 2.12, 'lin']]), wob(k, 3) * .005); arena(k);
      player({ num: '13', hN: kf(u, [[0, [60, -470]], [.9, [-130, -420]]]), hF: kf(u, [[0, [120, -470]], [.9, [20, -400]]]), ballBehind: hide > .5 ? [-130, -420] : null, ball: hide <= .5 ? kf(u, [[0, [96, -470]], [.9, [-130, -420]]]) : null, hr: kf(u, [[0, 0], [.6, 7], [e, 9]]), lean: -3,
        f: { mouth: 'wobble', brow: .6, browIn: 1, blush: pr(u, .25, .7), look: [kf(u, [[0, .2], [.5, .9], [.95, .9], [1.15, -.9], [e, -.9]]), .1], sweat: u > .7, lid: .05 } }, k);
    }
  },
  tall(k, d, q, D) {
    const t2 = q('awful') - .25, t3 = q('One') - .08;
    if (k < t2) {
      cam(kf(k, [[0, 40], [t2, 20, 'lin']]), kf(k, [[0, -250], [1.5, -520], [t2, -540, 'lin']]), kf(k, [[0, 1.3], [1.5, 1.04], [t2, 1.0, 'lin']])); arena(k);
      shadow(-60, 6, 170); shadow(250, 6, 130);
      player({ x: 265, s: .80, flip: 1, c1: '#7C5CFF', c2: '#5B3EDB', trim: '#fff', num: '4', skin: '#E0A578', skin2: '#B87A50', hN: [-60, -340], hF: [80, -350], hr: -20, seed: 2, f: { look: [.4, -1], mouth: 'open', brow: 1, hairc: '#5A3218', stache: false } }, k);
      player({ x: -70, num: '13', hN: [-104, -388], hF: [120, -396], ed: -1, eF: 1, hr: 6, f: { mouth: 'smile', look: [.9, .7], brow: .3 } }, k);
      const u = pr(k, q('over') - .2, .7, 'out'), y = -768 * u; ctx.strokeStyle = INK; ctx.lineWidth = 20; const ln = () => { ctx.beginPath(); ctx.moveTo(-262, 0); ctx.lineTo(-262, y); ctx.moveTo(-296, y); ctx.lineTo(-60, y); ctx.moveTo(-296, 0); ctx.lineTo(-228, 0); ctx.stroke(); }; if (u > 0) { ln(); ctx.strokeStyle = C.hi; ctx.lineWidth = 9; ln(); const p = pr(k, q('over') + .2, .3, 'back'); ctx.save(); ctx.translate(-292, -852); ctx.scale(p, p); text(D.height, 0, 0, 150, C.cream, { sw: 28 }); ctx.restore(); }
    } else if (k < t3) {
      const u = k - t2 + .35, m = over(u), F = .62, hit = m.rel + F, b0 = [120, -836], sc = Math.exp(-Math.max(0, u - hit) * 7) * (u > hit ? 1 : 0);
      cam(300 + Math.sin(u * 80) * 14 * sc, -640 + Math.cos(u * 70) * 12 * sc, kf(u, [[.35, .80], [hit, .86], [hit + 1, .9, 'lin']])); arena(k); hoop(u, -9, hit); shadow(0, 6, 160);
      const fly = u < hit ? flight(u - m.rel, b0, [RIM[0] - 58, RIM[1] - 46], F, 230) : flight(u - hit, [RIM[0] - 58, RIM[1] - 46], [190, 160], 1.0, 330);
      player({ num: '13', hip: m.hip, lean: m.lean, ...hands(...m.b), fN: m.fN, fF: m.fF, hr: -10, ball: u < m.rel ? [m.b[0], m.b[1] - 8] : null, f: { look: [.8, -.7], mouth: u > hit ? 'sad' : 'flat', browIn: u > hit ? 1 : 0, brow: u > hit ? .5 : 0 } }, k);
      if (u >= m.rel) ball(...fly, 58, u * 9); rimFront(hit, u); if (u > hit) burst(RIM[0] - 190, RIM[1] - 190, pr(u, hit, .16, 'back') * (1 - pr(u, hit + .8, .15)), 'CLANK', C.bad);
    } else {
      const u = k - t3; cam(0, -700, kf(u, [[0, 1.0], [d - t3, 1.07, 'lin']])); arena(k); const n = Math.round(D.pct * pr(u, .1, .8, 'out'));
      board(0, -960, 860, 470, 'FREE THROWS MADE', n + '%', C.bad, 46);
      for (let i = 0; i < 10; i++) { const p = pr(u, .25 + i * .07, .28, 'back'), x = -372 + (i % 5) * 186, y = -540 + Math.floor(i / 5) * 190; if (p <= 0) continue; ctx.save(); ctx.translate(x, y); ctx.scale(p, p); const ok = i < D.pct / 10; if (!ok) ctx.globalAlpha = .38; ball(0, 0, 70, i); ctx.globalAlpha = 1; if (!ok) { const l = () => { ctx.beginPath(); ctx.moveTo(-44, -44); ctx.lineTo(44, 44); ctx.moveTo(44, -44); ctx.lineTo(-44, 44); ctx.stroke(); }; ctx.lineCap = 'round'; ctx.strokeStyle = INK; ctx.lineWidth = 36; l(); ctx.strokeStyle = C.bad; ctx.lineWidth = 20; l(); } ctx.restore(); }
    }
  },
  under(k, d, q, D) {
    const t2 = q('shot') - .3;
    if (k < t2) {                             // a kid throws it first, the giant looks down and watches
      const u = k - (q('kids') - .95), m = under(u); cam(kf(k, [[0, 60], [t2, 120, 'lin']]), -420, kf(k, [[0, 1.08], [t2, 1.18, 'lin']])); arena(k); shadow(-150, 6, 170); shadow(200, 30, 100);
      player({ x: -170, num: '13', hN: [-100, -400], hF: [40, -540], eF: -1, hr: 15, lean: 5, f: { look: [.9, 1], mouth: 'flat', brow: .8 } }, k);
      const s = .52, bx = 200, by = 24; player({ x: bx, y: by, s, hs: 1.45, c1: '#3FC1A5', c2: '#2A9580', trim: '#FFD23A', num: '1', skin: '#C98A5E', skin2: '#A2663E', hip: m.hip, lean: m.lean, ...hands(...m.b), fN: m.fN, fF: m.fF, ball: u < m.rel ? m.b : null, seed: 3, f: { hair: 'kid', mouth: 'smile', brow: .6, look: [.6, -.6], hairc: '#3A1D10' } }, k);
      if (u >= m.rel) { const f = flight(u - m.rel, [bx + 176 * s, by - 640 * s], [760, -700], .8, 260); ball(...f, 58 * s, u * 6); }
    } else {
      const u = (k - t2) * .92 + .12, m = under(u), F = .95, sw = m.rel + F, b0 = [176, -640];
      cam(kf(u, [[.12, 40], [.9, 90], [sw, 330], [d, 350]]), kf(u, [[.12, -400], [.9, -440], [sw, -720], [d, -740]]), kf(u, [[.12, 1.2], [.9, 1.12], [sw, .84], [d, .9, 'lin']])); arena(k); hoop(u, sw); shadow(0, 6, 200);
      if (u > m.rel) { ctx.setLineDash([4, 34]); ctx.lineCap = 'round'; ctx.lineWidth = 13; ctx.strokeStyle = '#FFD23A'; ctx.beginPath(); for (let i = 0; i <= 40; i++) { const x = i / 40 * F; if (x > u - m.rel) break; ctx.lineTo(...flight(x, b0, [RIM[0], RIM[1] - 10], F, 330)); } ctx.stroke(); ctx.setLineDash([]); }
      player({ num: '13', hip: m.hip, lean: m.lean, ...hands(...m.b), fN: m.fN, fF: m.fF, hr: u > m.rel ? -14 : -4, ball: u < m.rel ? m.b : null, f: { look: [.8, u > m.rel ? -.9 : -.2], mouth: u > sw ? 'smile' : 'flat', brow: .5 } }, k);
      if (u >= m.rel) { const f = u < sw ? flight(u - m.rel, b0, [RIM[0], RIM[1] - 10], F, 330) : [RIM[0], RIM[1] - 10 + (u - sw) * 520 + (u - sw) ** 2 * 900]; ball(...f, 54, -u * 6); } rimFront();
    }
  },
  rise(k, d, q, D) {
    const t2 = q('night') - .3;
    if (k < t2) {
      const c = q(D.to + '%'), sw = .42; cam(kf(k, [[0, 560], [.9, 330, 'io'], [t2, 330]]), kf(k, [[0, -1010], [.9, -900], [t2, -900]]), kf(k, [[0, 1.75], [.9, .98], [t2, 1.03, 'lin']])); arena(k, { flash: 1 }); hoop(k, sw);
      const y = k < sw ? RIM[1] - 420 * (1 - k / sw) : RIM[1] + (k - sw) * 520 + (k - sw) ** 2 * 900; ball(RIM[0], y, 54, k * 4); rimFront();
      const p = pr(k, .75, .5, 'out'); ctx.save(); ctx.translate(0, -900 * (1 - p)); board(190, -1100, 670, 400, 'FREE THROWS', Math.round(mix(D.from, D.to, pr(k, c - .1, .7, 'out'))) + '%', k > c + .4 ? C.good : C.led, 35, 1 + (k > c + .4 ? .5 + .5 * Math.sin(k * 8) : 0)); ctx.restore();
      shadow(120, 6, 170); const j = Math.abs(Math.sin(Math.max(0, k - c) * 5)) * 46 * (k > c ? 1 : 0); player({ x: 130, y: -j, num: '13', hN: [-150, -760], hF: [190, -780], ed: 1, eF: -1, hr: -6, f: { mouth: 'smile', brow: .8, look: [0, -.4] } }, k);
    } else {
      const u = k - t2, c = q(String(D.made)) - t2; cam(0, -700, kf(u, [[0, 1], [d - t2, 1.05, 'lin']])); arena(k, { flash: 1 }); const n = clamp(Math.floor((u - .25) / Math.max(.5, c + .25) * D.of), 0, D.of);
      board(0, -1130, 860, 330, '', Math.min(n, D.made) + '/' + D.of, C.good, 27);
      for (let i = 0; i < D.of; i++) { const p = pr(u, .25 + i * Math.max(.5, c + .25) / D.of, .22, 'back'); if (p <= 0) continue; const x = -427 + (i % 8) * 122, y = -815 + Math.floor(i / 8) * 128, ok = i < D.made; ctx.save(); ctx.translate(x, y); ctx.scale(p, p); if (ok) ball(0, 0, 50, i * .7); else { ctx.globalAlpha = .8; ctx.beginPath(); ctx.arc(0, 0, 50, 0, 7); ctx.fillStyle = '#1B0F48'; ctx.fill(); ctx.lineWidth = 8; ctx.strokeStyle = '#7F68C8'; ctx.setLineDash([14, 12]); ctx.stroke(); ctx.setLineDash([]); } ctx.restore(); }
    }
  },
  fall(k, d, q, D) {
    const t2 = q('Years') - .1;
    if (k < t2) {
      const m = under(.62), u = pr(k, q('stopped') - .35, .5); cam(10, mix(-430, -540, u), kf(k, [[0, 1.12], [t2, 1.32, 'lin']])); arena(k); shadow(0, 6, 190);
      const b = [mix(m.b[0], 90, u), mix(m.b[1], -430, u)]; player({ num: '13', hip: m.hip.map(v => v * (1 - u)), lean: m.lean * (1 - u), ...hands(...b), fN: m.fN, fF: m.fF, ball: b, hr: u * 6, f: { look: [kf(k, [[0, .5], [.4, .5], [.55, -.9], [.95, -.9], [1.1, .9], [t2, .9]]), 0], mouth: u > .5 ? 'sad' : 'flat', brow: .4, browIn: u, blush: u * .8 } }, k);
    } else {
      const u = k - t2, c = q(D.to + '%') - t2, f = pr(u, .25, Math.max(.4, c), 'in'), hit = .25 + Math.max(.4, c), sc = u > hit ? Math.exp(-(u - hit) * 7) : 0;
      cam(Math.sin(u * 90) * 22 * sc, -760 + Math.cos(u * 77) * 22 * sc, 1 + .06 * sc); arena(k); const v = Math.round(mix(D.from, D.to, f)), y = mix(-1240, -800, f); board(0, y, 880, 470, 'FREE THROWS', v + '%', f > .35 ? C.bad : C.led, 47, 1);
      if (u > hit) for (let i = 0; i < 16; i++) { const p = u - hit, a = rnd(i) * 6.28; ctx.fillStyle = `rgba(255,220,180,${Math.max(0, .5 - p)})`; ctx.beginPath(); ctx.arc(Math.cos(a) * (460 + p * 420), y + 230 + Math.sin(a) * 40, 26 + p * 60, 0, 7); ctx.fill(); }
      shadow(0, 60, 200); player({ x: 0, y: 60, s: .62, num: '13', hN: [-80, -330], hF: [70, -330], lean: 10, hr: 18, f: { look: [.2, .9], mouth: 'sad', browIn: 1, brow: .3, lid: .35 } }, k);
    }
  },
  quote(k, d, q, D) {
    const c1 = q('felt') - .35, c2 = q('know') - .3; cam(0, 0, kf(k, [[0, 1.0], [d, 1.06, 'lin']]), -.012);
    const g = ctx.createRadialGradient(0, -200, 60, 0, -100, 1100); g.addColorStop(0, '#5A35C9'); g.addColorStop(1, '#0E0630'); ctx.fillStyle = g; ctx.fillRect(-1500, -1500, 3000, 3500);
    ctx.save(); ctx.translate(-20, 505); ctx.scale(1.42, 1.42); player({ num: '13', hN: [-120, -300], hF: [110, -300], lean: 4, hr: 12, f: { look: [.3, .9], mouth: k > c2 ? 'sad' : 'flat', brow: .3, browIn: 1, lid: .3, blush: k > c1 ? .5 : 0 } }, k); ctx.restore();
    const e = pr(k, -.12, .34, 'out'); ctx.save(); ctx.translate(0, 760 * (1 - e)); ctx.translate(0, 165); ctx.rotate(.018);
    path('M-478,-250 C-300,-292 -120,-282 0,-242 C120,-282 300,-292 478,-250 L478,390 C300,350 120,360 0,396 C-120,360 -300,350 -478,390Z', '#6B3A1C', INK, 20); path('M-456,-262 C-300,-300 -120,-290 0,-250 L0,372 C-120,336 -300,328 -456,366Z', '#FFF6E2'); path('M456,-262 C300,-300 120,-290 0,-250 L0,372 C120,336 300,328 456,366Z', '#F6E8C9'); path('M0,-250 L0,372', null, 'rgba(90,50,20,.35)', 10);
    D.lines.forEach((s, i) => { const c = [c1, c2][i], p = pr(k, c, .3, 'out'); if (p <= 0) return; ctx.save(); ctx.globalAlpha = p; ctx.translate(0, (i ? 150 : -40) + 20 * (1 - p)); const px = i ? 92 : 112; ctx.font = `${px}px HoopsDisplay`; const w = ctx.measureText(s).width; if (i) { ctx.fillStyle = '#FFD23A'; ctx.fillRect(-w / 2 - 14, -px * .82, (w + 28) * pr(k, c + .15, .55), px * 1.02); } text(s, 0, 0, px, INK, { sw: 0 }); ctx.restore(); });
    text(D.credit, 0, 268, 44, '#7A5230', { sw: 0, font: 'HoopsText' }); ctx.restore();
  },
  choice(k, d, q, D) {
    const u = k, w = q('Would'); const half = (x, col, col2, fn) => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.beginPath(); ctx.rect(x, 0, 540, H); ctx.clip(); const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, col); g.addColorStop(1, col2); ctx.fillStyle = g; ctx.fillRect(x, 0, 540, H); ctx.translate(x + 270, 1250); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283 + k * .12; ctx.fillStyle = 'rgba(255,255,255,.05)'; ctx.beginPath(); ctx.moveTo(0, -420); ctx.lineTo(Math.cos(a) * 1600, -420 + Math.sin(a) * 1600); ctx.lineTo(Math.cos(a + .26) * 1600, -420 + Math.sin(a + .26) * 1600); ctx.fill(); } fn(); ctx.restore(); };
    const loop = (u % 2.1), a = over(clamp(loop, 0, 2)), b = under(clamp(loop, 0, 2)), eL = pr(k, 0, .4, 'out'), eR = pr(k, .12, .4, 'out');
    const P = (m, f) => { ctx.scale(.86, .86); shadow(0, 4, 170); player({ x: -30, num: '13', hip: m.hip, lean: m.lean, ...hands(...m.b), fN: m.fN, fF: m.fF, ball: loop < m.rel ? m.b : null, hr: -6, f }, k); if (loop >= m.rel && loop < m.rel + .8) ball(...flight(loop - m.rel, [m.b[0] - 30, m.b[1]], [520, -1000], .8, 260), 58, k * 5); };
    half(0, '#3B1E9E', '#160A44', () => { ctx.translate(-560 * (1 - eL), 0); P(a, { look: [.8, -.5], mouth: 'flat', lid: .35, brow: .2 }); });
    half(540, '#FF9A33', '#C24A08', () => { ctx.translate(560 * (1 - eR), 0); P(b, { look: [.8, -.6], mouth: 'smile', brow: .5, blush: .6 }); });
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = INK; ctx.fillRect(531, 0, 18, H);
    const p1 = pr(k, .35, .35, 'back'), p2 = pr(k, .55, .35, 'back'); const lab = (x, p, s, v, col) => { ctx.save(); ctx.translate(x, 330); ctx.scale(p, p); text(s, 0, 0, 76, C.cream, { sw: 20 }); text(v, 0, 140, 150, col, { sw: 28 }); ctx.restore(); };
    lab(270, p1, D.a || 'LOOKS COOL', D.av || '38%', C.bad); lab(810, p2, D.b || 'LOOKS SILLY', D.bv || '61%', '#FFF04A');
    if (HOST) { const p = pr(k, w - .1, .4, 'back'); const s = 400; if (p > 0) ctx.drawImage(HOST, 540 - s / 2, 1330 - s * p * .98 + (1 - p) * 500 + Math.sin(k * 6) * 6, s, s); }
  }
};

// ---------- story scenes live in assets/hoops/stories/<story>.js: HOOPS.story(kit => ({ scenes, noVig }))
const NOVIG = ['choice'];
// ---------- drawing shared by the stories, in screen space
function panel(x0, x1, col, k) {                    // a flat colour field with slow rays, in screen space
  const c = ctx; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.beginPath(); c.rect(x0, 0, x1 - x0, H); c.clip();
  const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, col[0]); g.addColorStop(1, col[1]); c.fillStyle = g; c.fillRect(x0, 0, x1 - x0, H);
  c.translate(540, 860); c.fillStyle = 'rgba(255,255,255,.055)';
  for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283 + k * .14; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a) * 1700, Math.sin(a) * 1700); c.lineTo(Math.cos(a + .22) * 1700, Math.sin(a + .22) * 1700); c.fill(); }
  c.restore();
}
function label(s, x, y, px, col, p = 1, a = 0) { if (p <= 0) return; const c = ctx; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.translate(x, y); c.rotate(a); c.scale(p, p); text(s, 0, 0, px, col, { sw: px * .22 }); c.restore(); }
function stamp(s, x, y, px, col, u, a = -.1) { const p = pr(u, 0, .16, 'out'); if (u <= 0) return; const c = ctx; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.translate(x, y); c.rotate(a); c.scale(mix(2.3, 1, p), mix(2.3, 1, p)); c.globalAlpha = p; c.font = `${px}px HoopsDisplay`; const w = c.measureText(s).width / 2 + px * .35; rr(-w, -px * .74, w * 2, px * 1.42, 18); c.fillStyle = 'rgba(18,10,36,.82)'; c.fill(); c.lineWidth = 14; c.strokeStyle = col; c.stroke(); text(s, 0, px * .37, px, col, { sw: 0 }); c.restore(); }
const KIT = { LK, LW, edge, get story() { return TL.id || ''; }, get ctx() { return ctx; }, swap(c) { const was = ctx; ctx = c; return was; }, get F() { return F; }, frame(f) { const was = F; F = f; return was; }, TALL, WIDE, get host() { return HOST; }, get cast() { return TL.cast || {}; }, F57, capsule, limb, ik, face, W, H, INK, C, G, E, clamp, mix, pr, kf, rnd, wob, path, text, rr, ball, board, led, cam, arena, shadow, hoop, rimFront, RIM, player, hands, flight, burst, under, over, panel, label, stamp };

// ---------- captions
function captions(t) {
  const g = TL.captions.find(c => t >= c.start - .03 && t < c.end); if (!g) return;
  ctx.setTransform(1, 0, 0, 1, 0, 0); if (LK.caption) { ctx.save(); LK.caption(KIT, g, t); ctx.restore(); return; } const px = F.cap.px, p = pr(t, g.start - .03, .12, 'back'); ctx.font = `${px}px HoopsDisplay`;
  const sp = px * .25, ws = g.words.map(w => w.text.toUpperCase()), wd = ws.map(s => ctx.measureText(s).width), tot = wd.reduce((a, b) => a + b, 0) + sp * (ws.length - 1), k = Math.min(1, F.cap.max / tot);
  ctx.translate(F.cx, F.cap.y); ctx.scale(k * mix(.86, 1, p), k * mix(.86, 1, p)); let x = -tot / 2;
  ws.forEach((s, i) => { const on = t >= g.words[i].start - .02 && (i === ws.length - 1 || t < g.words[i + 1].start - .02); text(s, x + wd[i] / 2, 0, px, on ? C.cap : '#FFFFFF', { sw: px * .25 }); x += wd[i] + sp; });
}

function draw(t) {
  let i = TL.scenes.findIndex((s, n) => n === TL.scenes.length - 1 || t < TL.scenes[n + 1].start); const s = TL.scenes[i], k = t - s.start, d = s.duration;
  const n = w => w.toLowerCase().replace(/[^a-z0-9%]/g, ''), cue = w => { const m = s.words.find(x => n(x.text) === n(w)); if (!m) throw new Error('cue not found: ' + w + ' in scene ' + s.id); return m.start; };
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.filter = 'none'; ctx.lineCap = 'round'; ctx.clearRect(0, 0, F.w, F.h);
  S[s.type](k, d, cue, s.data || {}, s);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; if (!NOVIG.includes(s.type)) { ctx.globalAlpha = LK.name ? LK.vig ?? .5 : 1; ctx.drawImage(G.vig, 0, 0, F.w, F.h); ctx.globalAlpha = 1; }
  const cut = i > 0 && !LK.hard ? k : 9; if (LK.cut) { if (cut < .3 && s.type === 'toon') { ctx.save(); LK.cut(KIT, cut, i * 3 + 1); ctx.restore(); } } else if (cut < .12) { ctx.fillStyle = `rgba(255,236,205,${.55 * (1 - cut / .12)})`; ctx.fillRect(0, 0, F.w, F.h); }   // a flash on the cut
  if (LK.post && !HOOPS.bare) { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.save(); LK.post(KIT, t); ctx.restore(); }
  captions(t);
}
// flying shots (pipeline/fly): pictures drawn before the film; prep(t) loads the ones that moment t needs
const FLY = KIT.fly = {}; async function prep(t) { for (const f of TL.flights || []) if (t > f.t0 - .2 && t < f.t1 + .2) { const n = Math.min(f.n - 1, Math.max(0, Math.floor((t - f.t0) * (f.fps || 30) + (f.fps ? .01 : .5)))); if (FLY[f.name] && FLY[f.name].n === n) continue; const im = new Image(); im.src = `fly/${f.name}/${String(n).padStart(4, '0')}.jpg`; try { await im.decode(); FLY[f.name] = { n, im }; } catch (e) { FLY[f.name] = FLY[f.name] || null; } } }
window.HOOPS = { prep, story(fn) { const o = fn(KIT); Object.assign(S, o.scenes); NOVIG.push(...(o.noVig || [])); }, init(canvas, tl, host) { ctx = canvas.getContext('2d'); TL = tl; HOST = host; F = tl.wide ? WIDE : TALL; Object.assign(C, tl.theme || {}); build(); }, draw };
})();
