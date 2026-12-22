/* 19-18, the lowest-scoring game in NBA history (hb-stall-s1-19-18).
   One idea runs through it: a board that barely moves. It opens and closes on the same red 18. */
HOOPS.story(K => {
  const { W, H, INK, C, clamp, mix, pr, kf, rnd, wob, path, text, rr, ball, board, cam, arena, shadow, hoop, rimFront, RIM, player, hands, flight, over, panel, label, stamp } = K;
  const LAKE = { c1: '#6CC4FF', c2: '#3B97DE', trim: '#FFF3B0', chest: 'LAKERS' };
  const PIST = { c1: '#F2574E', c2: '#C2322B', trim: '#fff', chest: 'PISTONS' };
  const SK = [['#E0A578', '#B87A50'], ['#D9A07A', '#AE7450'], ['#EDB98E', '#C28A60'], ['#C98A5E', '#A2663E']], HAIR = ['#5A3218', '#2A1810', '#A8743A', '#3A1D10'];
  const man = (T, i, o) => player({ ...T, skin: SK[i % 4][0], skin2: SK[i % 4][1], seed: i * 1.7, ...o, f: { hairc: HAIR[i % 4], stache: false, ...(o.f || {}) } }, o.t);
  const MIKAN = { glasses: 1, hairc: '#2A1810', stache: false };
  const opening = (k, z) => { cam(0, -930, z, wob(k, 1) * .004); arena(k); board(0, -1010, 800, 560, 'TOTAL POINTS', '18', C.bad, 58, 1 + .4 * Math.sin(k * 9)); };
  const stunned = k => { for (const x of [-300, 0, 300]) shadow(x, 6, 120); [[-300, 1], [300, 2], [0, 3]].forEach(([x, i]) => man(LAKE, i, { t: k, x, s: i === 3 ? .78 : .7, flip: x > 0, hN: i === 3 ? [-70, -790] : [-80, -340], hF: i === 3 ? [110, -780] : [110, -640], ed: i === 3 ? 1 : -1, eF: -1, hr: -14, f: { look: [x ? .5 : .1, -1], mouth: 'open', brow: 1 } })); };

  function clock(x, y, r, a, b) {                     // a wall clock with two hands
    const c = K.ctx; c.save(); c.translate(x, y); c.beginPath(); c.arc(0, 0, r + 14, 0, 7); c.fillStyle = INK; c.fill(); c.beginPath(); c.arc(0, 0, r, 0, 7); c.fillStyle = '#FFF6E2'; c.fill();
    c.strokeStyle = INK; c.lineCap = 'round'; for (let i = 0; i < 12; i++) { const t = i / 12 * 6.283; c.lineWidth = i % 3 ? 6 : 12; c.beginPath(); c.moveTo(Math.cos(t) * r * .82, Math.sin(t) * r * .82); c.lineTo(Math.cos(t) * r * .92, Math.sin(t) * r * .92); c.stroke(); }
    for (const [ang, len, w, col] of [[b, .5, 18, INK], [a, .74, 12, C.bad]]) { c.lineWidth = w; c.strokeStyle = col; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.sin(ang) * r * len, -Math.cos(ang) * r * len); c.stroke(); } c.beginPath(); c.arc(0, 0, 14, 0, 7); c.fillStyle = INK; c.fill(); c.restore();
  }

  const scenes = {
    low(k, d, q) {
      const n = q('18') - .04, a = q('In') - .1, w = q('whole') - .1, b = q('And') - .08, o = q('one') - .06, c = K.ctx, hit = k > n ? Math.exp(-(k - n) * 7) : 0;
      if (k < a) { opening(k, kf(k, [[0, 1.16], [.1, 1.16], [.55, .8, 'out'], [n, .83, 'lin'], [n + .1, .9, 'out'], [a, .86]]) + hit * .05); stunned(k); }
      else if (k < b) {                                // all four quarters: 7 + 6 + 4 + 1
        const u = k - a; cam(0, -930, kf(u, [[0, .96], [b - a, 1.02, 'lin']])); arena(k); const v = [7, 6, 4, 1], at = i => w - .2 + i * .2, sum = v.reduce((s, x, i) => s + (k > at(i) ? x : 0), 0);
        board(0, -1140, 700, 420, 'WHOLE GAME', String(sum), C.bad, 40, 1);
        v.forEach((x, i) => { const p = pr(k, at(i), .24, 'back'); if (p <= 0) return; c.save(); c.translate(-315 + i * 210, -700); c.scale(p, p); rr(-92, -120, 184, 250, 24); c.lineWidth = 18; c.strokeStyle = INK; c.stroke(); c.fillStyle = i === 3 ? C.bad : '#FFF6E2'; c.fill(); text('Q' + (i + 1), 0, -52, 58, i === 3 ? '#fff' : '#7A5230', { sw: 0, font: 'HoopsText' }); text(String(x), 0, 96, 150, i === 3 ? '#fff' : INK, { sw: 0 }); c.restore(); });
      } else {
        const e = pr(k, b, .3, 'out'); cam(0, -800, kf(k, [[b, .9], [d, .97, 'lin']])); arena(k, { flash: k > o ? 1 : 0 });
        board(mix(-700, -232, e), -1130, 400, 420, 'PISTONS', '19', C.good, 30, 1); board(mix(700, 232, e), -1130, 400, 420, 'LAKERS', '18', C.bad, 30, 1);
        for (const x of [-235, 235]) shadow(x, 6, 130);
        man(PIST, 0, { t: k, x: -235, s: .82, hN: [-150, -760 + Math.sin(k * 12) * 16], hF: [170, -760 - Math.sin(k * 12) * 16], ed: 1, eF: -1, f: { mouth: 'smile', brow: .8 } }); man(LAKE, 3, { t: k, x: 235, s: .82, flip: 1, hN: [-60, -330], hF: [80, -330], lean: 10, hr: 16, f: { mouth: 'sad', brow: .8, browIn: .8, look: [.2, .8] } });
        if (k > o) stamp('LOST BY 1', 540, 735, 120, C.bad, k - o, -.05);
      }
    },

    hold(k, d, q) {
      const t2 = q('So') - .1, h = q('And') - .08, c = K.ctx;
      if (k < t2) {                                    // small team, big team
        const n = q('outplay') - .2; cam(kf(k, [[0, 0], [t2, 20, 'lin']]), -640, kf(k, [[0, .84], [t2, .92, 'lin']])); arena(k, { flash: 1 }); board(0, -1100, 700, 360, 'NOVEMBER', '1950', C.led, 28, 1);
        for (const x of [-290, 60, 300]) shadow(x, 6, 140);
        man(LAKE, 2, { t: k, x: 335, s: .84, flip: 1, hN: [-90, -350], hF: [110, -350], f: { look: [.8, .2], mouth: 'smile', browIn: -.8 } }); man(LAKE, 1, { t: k, x: 95, s: 1.0, flip: 1, chest: null, num: '99', skin: '#E0A578', skin2: '#B87A50', hN: [-116, -400], hF: [120, -400], ed: -1, f: { ...MIKAN, look: [.8, .8], mouth: 'smile', browIn: -.9 } });
        man(PIST, 0, { t: k, x: -300, s: .68, hip: [0, k > n ? 30 : 0], hN: [-60, -340], hF: k > n ? [60, -430] : [96, -340], hr: -12, f: { look: [.9, -.8], mouth: k > n ? 'wobble' : 'flat', brow: k > n ? 1 : .3, browIn: k > n ? 1 : 0, sweat: k > n } });
      } else {                                         // nothing happens, for a very long time
        const u = k - t2, w = k > h ? k - h : 0; cam(20, kf(k, [[t2, -640], [d, -610, 'lin']]), kf(k, [[t2, .92], [h, .96, 'lin'], [h + .3, 1.06], [d, 1.12, 'lin']])); arena(k);
        clock(20, -1075, 135, u * 13, u * 2.4); for (const x of [-10, 330]) shadow(x, 6, 150);
        man(LAKE, 2, { t: k, x: 345, s: .8, flip: 1, hN: [-70, -330 + pr(k, h, .4) * 20], hF: [90, -330], lean: 14 * pr(k, h, .5), hr: 18 * pr(k, h, .5), f: { look: [.7, 0], lid: k > h ? 1 : .35, mouth: k > h ? 'open' : 'flat' } });
        man(PIST, 0, { t: k, x: -40, s: .98, ...hands(70, -430), ball: [70, -430], f: { look: [Math.sin(u * 2.6) * .95, 0], mouth: 'flat', brow: .3 } });
        if (w > 0) {                                   // cobweb and spider on the ball
          const p = pr(w, .05, .6), bx = 30, by = -420; c.save(); c.globalAlpha = p; c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 4; c.lineCap = 'round'; const R = 120 * p; c.beginPath(); for (let i = 0; i < 7; i++) { const a = -2.9 + i * .47; c.moveTo(bx, by - 20); c.lineTo(bx + Math.cos(a) * R * 1.15, by - 20 + Math.sin(a) * R * 1.15); } for (const r of [.4, .7, 1]) for (let i = 0; i < 6; i++) { const a = -2.9 + i * .47, b = a + .47, m = (a + b) / 2; c.moveTo(bx + Math.cos(a) * R * r, by - 20 + Math.sin(a) * R * r); c.quadraticCurveTo(bx + Math.cos(m) * R * r * .86, by - 20 + Math.sin(m) * R * r * .86, bx + Math.cos(b) * R * r, by - 20 + Math.sin(b) * R * r); } c.stroke(); c.restore();
          const sy = by + 70 + pr(w, .1, .8, 'out') * 100; c.strokeStyle = '#fff'; c.lineWidth = 4; c.beginPath(); c.moveTo(bx, by + 50); c.lineTo(bx, sy); c.stroke(); c.save(); c.translate(bx, sy); c.rotate(Math.sin(k * 5) * .15); c.strokeStyle = INK; c.lineWidth = 7; c.beginPath(); for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { c.moveTo(0, 6); c.lineTo(s * 30, -14 + i * 13 + Math.sin(k * 14 + i) * 3); c.lineTo(s * 44, 6 + i * 13); } c.stroke(); c.beginPath(); c.arc(0, 8, 21, 0, 7); c.fillStyle = INK; c.fill(); for (const s of [-7, 7]) { c.beginPath(); c.arc(s, 6, 6.5, 0, 7); c.fillStyle = '#fff'; c.fill(); c.beginPath(); c.arc(s, 8, 3, 0, 7); c.fillStyle = INK; c.fill(); } c.restore();
          for (let i = 0; i < 3; i++) { const z = (w * .8 + i * .34) % 1.02, x = 270 - z * 60 + i * 6, y = -700 - z * 170; c.save(); c.globalAlpha = Math.min(1, 3 * (1 - z)) * pr(w, .1, .2); text('Z', x, y, 50 + z * 60, '#fff', { sw: 18 }); c.restore(); }
        }
      }
    },

    boo(k, d, q) {
      const t2 = q('The') - .1, cl = q('clock') - .1, s1 = q('stomp') - .02, c = K.ctx;
      if (k < t2) {
        cam(RIM[0] + 20, -1090, kf(k, [[0, 1.12], [t2, 1.24, 'lin']])); arena(k); hoop(k); rimFront(); const p = .55 + .45 * Math.sin(k * 14); c.save(); c.translate(RIM[0] + 120, -1530); c.setLineDash([26, 20]); c.lineWidth = 12; c.strokeStyle = `rgba(255,255,255,${p})`; c.beginPath(); c.roundRect(-150, -100, 300, 200, 24); c.stroke(); c.setLineDash([]); text('?', 0, 62, 170, '#fff', { sw: 0 }); c.restore();
        if (k > cl) stamp('NO SHOT CLOCK', 500, 1110, 120, C.bad, k - cl);
      } else {
        const u = k - t2, st = [0, .3, .6].reduce((m, o) => Math.max(m, k > s1 + o ? Math.exp(-(k - s1 - o) * 9) : 0), 0); c.save(); cam(Math.sin(k * 90) * 14 * st, -650 + Math.cos(k * 80) * 22 * st, kf(u, [[0, .94], [d - t2, 1.02, 'lin']])); arena(k);
        const cols = ['#8E6BFF', '#FF8A3A', '#3FC1A5', '#FFD23A', '#E86AA6', '#6CC4FF', '#B7A6E8'];
        for (const [row, n, y, s] of [[0, 5, -330, .66], [1, 4, -90, .8]]) for (let i = 0; i < n; i++) { const id = row * 5 + i, x = (i - (n - 1) / 2) * (row ? 262 : 215), hop = k > s1 - .1 ? Math.abs(Math.sin((k - s1) * 10.47 + (id % 2 ? 0 : 0))) * 44 : Math.abs(Math.sin(k * 8 + id * 2)) * 10; man({ c1: cols[id % 7], c2: cols[id % 7], trim: '#fff' }, id, { t: k, x, y: y - hop, s, flip: x > 0, hN: id % 3 ? [-34, -640] : [-130, -800], hF: id % 3 ? [96, -640] : [150, -800], ed: id % 3 ? -1 : 1, eF: id % 3 ? 1 : -1, hr: Math.sin(k * 9 + id) * 5, f: { mouth: 'open', browIn: -1.3, look: [.3, .4], blush: .5, hair: id % 4 === 2 ? 'afro' : undefined } }); }
        c.restore(); for (let i = 0; i < 3; i++) { const p = pr(u, .3 + i * .3, .22, 'back'); label(['BOO!', 'BOOO!', 'BOOOOO!'][i], [235, 790, 520][i] + Math.sin(k * 30 + i) * 5, [320, 340, 480][i], [120, 130, 150][i], ['#fff', '#FFD23A', '#FF8A8A'][i], p, [-.14, .1, -.05][i]); }
      }
    },

    mikan(k, d, q) {
      const n = q('15') - .1, t2 = q('The') - .1, th = q('Three') - .08, c = K.ctx;
      if (k < t2) {
        cam(0, -640, kf(k, [[0, .84], [t2, .92, 'lin']])); arena(k, { flash: 1 }); const g = c.createRadialGradient(0, -460, 60, 0, -460, 720); g.addColorStop(0, 'rgba(255,210,58,.5)'); g.addColorStop(1, 'rgba(255,210,58,0)'); c.fillStyle = g; c.fillRect(-900, -1400, 1800, 1800);
        board(0, -1100, 720, 380, 'GEORGE MIKAN', String(Math.round(15 * pr(k, .1, Math.max(.2, n), 'lin'))), C.good, 32, 1); shadow(0, 6, 190); const j = Math.abs(Math.sin(k * 5)) * 16;
        player({ ...LAKE, chest: null, num: '99', y: -j, skin: '#E0A578', skin2: '#B87A50', hN: [-150, -700], hF: [178, -560 - j], ed: 1, eF: 1, f: { ...MIKAN, mouth: 'smile', brow: .7, look: [0, 0] } }, k); ball(178, -628 - j * 2, 56, k * 3);
      } else {
        const u = k - t2; cam(0, -640, kf(u, [[0, .9], [d - t2, .98, 'lin']])); arena(k); board(0, -1080, 800, 400, 'REST OF THE TEAM', k > th ? '3' : '0', C.bad, 33, 1);
        for (let i = 0; i < 4; i++) { const x = -330 + i * 220, p = pr(u, i * .06, .3, 'out'); shadow(x, 6, 105); man(LAKE, i, { t: k, x, y: 0, s: .74 * p + .001, flip: i > 1, hN: i % 2 ? [-60, -330] : [30, -690], hF: [84, -330], lean: k > th ? 10 : 0, hr: k > th ? 16 : 0, f: { look: [k > th ? .1 : [-.8, .8][i % 2], k > th ? .9 : 0], mouth: k > th ? 'sad' : 'wobble', brow: .8, browIn: .9, blush: k > th ? .7 : .2, sweat: i % 2 } }); }
      }
    },

    shot(k, d, q) {
      const hit = q('it') + .1, F = .62, R = .85, u = k - (hit - R - F), b2 = q('19') - .1, fin = q('18') - .08;
      if (k < b2) {
        const m = over(Math.max(0, u)), air = u >= R, X = -330, b0 = [X + 120 * .9, -836 * .9], tk = Math.exp(-((k * 2) % 1) * 5) * (k < q('finally') ? 1 : .3);
        cam(kf(k, [[0, -60], [hit - F, 20], [hit, 210]]), -720, kf(k, [[0, .8], [.9, .84, 'lin'], [hit - F, .8], [hit, .84]]) + tk * .012); arena(k, { flash: k > hit ? 1 : 0 }); hoop(k, hit); for (const x of [X, 30]) shadow(x, 6, 150);
        board(-30, -1330, 700, 330, k > hit + .12 ? null : 'PISTONS - LAKERS', k > hit + .12 ? '19-18' : '17-18', k > hit + .12 ? C.good : C.led, 22, 1);
        const jump = clamp((u - .55) / .3) * (1 - clamp((u - 1.25) / .3)); player({ ...LAKE, chest: null, num: '99', x: 40, y: -jump * 60, s: .98, flip: 1, skin: '#E0A578', skin2: '#B87A50', hN: [mix(-40, -20, jump), mix(-480, -850, jump)], hF: [mix(120, 90, jump), mix(-470, -870, jump)], ed: -1, eF: 1, f: { ...MIKAN, look: [.8, -.6], mouth: k > hit ? 'open' : 'flat', brow: k > hit ? 1 : 0, browIn: k > hit ? 0 : -.8 } }, k);
        man(PIST, 0, { t: k, x: X, s: .9, hip: m.hip, lean: m.lean, ...hands(...m.b), fN: m.fN, fF: m.fF, hr: -8, ball: air ? null : [m.b[0], m.b[1] - 8], f: { look: [.8, -.6], mouth: k > hit ? 'smile' : 'flat', brow: .4, sweat: !air } });
        if (air) { const p = k < hit ? flight(u - R, b0, [RIM[0], RIM[1] - 10], F, 330) : [RIM[0], RIM[1] - 10 + (k - hit) * 520 + (k - hit) ** 2 * 900]; ball(...p, 54, -u * 7); } rimFront();
      } else {
        cam(0, -760, kf(k, [[b2, .96], [d, 1.03, 'lin']])); arena(k, { flash: 1 }); board(0, -1050, 840, 480, 'FINAL SCORE', k > fin ? '19-18' : '19-  ', C.good, 27, 1); for (const x of [-250, 0, 250]) shadow(x, 6, 120);
        [[-255, 0], [255, 2], [0, 1]].forEach(([x, i]) => man(PIST, i, { t: k, x, y: -Math.abs(Math.sin(k * 7 + i)) * 40, s: .76, flip: x > 0, hN: [-168, -806], hF: [196, -800], ed: 1, eF: -1, hr: -5, f: { mouth: 'smile', brow: .8, look: [0, -.3] } }));
      }
    },

    clock(k, d, q) {
      const t2 = q('the') - .1, p0 = q('shot') - .1, w = q('Why') - .06, z = d - .34, c = K.ctx;
      if (k < t2) {
        panel(0, W, ['#5A35C9', '#160A44'], k); cam(0, 0, kf(k, [[0, .98], [t2, 1.05, 'lin']])); const pos = clamp(k / (t2 - .15)) * 4, n = Math.min(4, Math.floor(pos + 1e-6)), fr = n >= 4 ? 0 : pos - n;
        const page = i => { rr(-330, -300, 660, 640, 30); c.fillStyle = '#FFF6E2'; c.fill(); c.save(); c.beginPath(); c.roundRect(-330, -300, 660, 640, 30); c.clip(); c.fillStyle = i === 4 ? C.hi : '#E2413B'; c.fillRect(-330, -300, 660, 150); c.restore(); text(String(1950 + i), 0, 200, 300, INK, { sw: 0 }); };
        rr(-352, -322, 704, 696, 40); c.fillStyle = INK; c.fill(); page(Math.min(4, n + 1)); if (n < 4) { c.save(); c.translate(fr * fr * 900, -fr * 260); c.rotate(fr * .7); page(n); c.restore(); } else page(4);
        for (const x of [-180, 180]) { rr(x - 20, -370, 40, 110, 20); c.fillStyle = '#C9C3DA'; c.strokeStyle = INK; c.lineWidth = 12; c.stroke(); c.fill(); }
      } else if (k < z) {                               // a clock drops in above the hoop, and suddenly everyone has to hurry
        const p = pr(k, p0, .3, 'back'), left = Math.max(0, 24 - Math.floor(Math.max(0, k - q('clock')) * 3)), X = 250; cam(kf(k, [[t2, 150], [w, 200, 'lin'], [w + .35, 250]]), kf(k, [[t2, -800], [w, -820, 'lin'], [w + .35, -1000]]), kf(k, [[t2, .84], [w, .9, 'lin'], [w + .35, 1.12]])); arena(k); hoop(k); rimFront();
        if (p > 0) { board(X, -1330 - (1 - p) * 700, 420, 330, null, String(left), k > w ? C.bad : C.led, 32, 1 + .5 * Math.sin(k * 12)); } shadow(-120, 6, 170);
        man(PIST, 0, { t: k, x: -120, s: .92, ...hands(96 + Math.sin(k * 30) * (p > .5 ? 7 : 0), -450), ball: [96 + Math.sin(k * 30) * (p > .5 ? 7 : 0), -450], hr: p > .5 ? -14 : 0, f: { look: [.7, p > .5 ? -1 : 0], mouth: p > .5 ? 'open' : 'flat', brow: p > .5 ? 1 : .2, sweat: p > .5 } });
      } else { opening(k - z, mix(1.24, 1.16, pr(k, z, .3))); stunned(k - z); }
    }
  };
  return { scenes, noVig: [] };
});
