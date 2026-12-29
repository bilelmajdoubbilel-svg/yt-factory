/* Eric Money, the player who scored for both teams in one game (hb-money-s1-both-teams).
   One idea runs through it: a seam. Left of the seam he wears purple (Nets), right of it orange (Sixers). */
HOOPS.story(K => {
  const { W, H, INK, C, clamp, mix, pr, kf, rnd, wob, path, text, rr, ball, board, cam, arena, shadow, hoop, rimFront, RIM, player, flight, panel, label, stamp } = K;
  const NETS = { c1: '#8A6BFF', c2: '#6243E0', trim: '#fff', chest: 'NETS', bg: ['#4A2BC4', '#1A0B52'] };
  const SIX = { c1: '#FF9330', c2: '#DE6A0C', trim: '#fff', chest: 'SIXERS', bg: ['#FFA03C', '#B8440A'] };
  const F = o => Object.assign({ hair: 'afro' }, o);
  const screen = () => K.ctx.setTransform(1, 0, 0, 1, 0, 0);

  function seam(x, fn) {                              // draw the same thing twice, once in each team's colours
    const c = K.ctx, m = c.getTransform();
    for (const [a, b, T] of [[0, x, NETS], [x, W, SIX]]) { if (b - a < 1) continue; c.save(); screen(); c.beginPath(); c.rect(a, 0, b - a, H); c.clip(); c.setTransform(m); fn(T); c.restore(); }
  }
  function seamLine(x) { if (x < 4 || x > W - 4) return; const c = K.ctx; c.save(); screen(); c.fillStyle = INK; c.fillRect(x - 10, 0, 20, H); c.fillStyle = '#fff'; c.fillRect(x - 3, 0, 6, H); c.restore(); }
  function sideHoop(x, y, s, flip, t, sw) { const c = K.ctx; c.save(); c.translate(x, y); c.scale(flip ? -s : s, s); c.translate(-RIM[0], -RIM[1]); hoop(t, sw); c.restore(); }
  function sideRim(x, y, s) { const c = K.ctx; c.save(); c.translate(x, y); c.scale(s, s); c.translate(-RIM[0], -RIM[1]); rimFront(); c.restore(); }
  const BALLS = [[-214, -626], [262, -626]], bob = k => Math.sin(k * 3.4) * 7;
  const both = (k, T, o = {}) => player({ ...T, hN: [-214, -548 + bob(k)], hF: [262, -548 + bob(k)], ed: -1, eF: 1, hr: Math.sin(k * 2) * 3, ...o, f: F({ look: [0, 0], mouth: 'smile', brow: .5, ...(o.f || {}) }) }, k);

  const half = T => T === NETS ? { mouth: 'sad', brow: .9, browIn: .9, look: [0, .5] } : { mouth: 'smile', brow: .9, look: [0, -.1] };
  function moods(k, x) {                              // rain on the losing side, confetti on the winning side
    const c = K.ctx; c.save(); screen(); c.beginPath(); c.rect(0, 0, Math.max(0, x), H); c.clip(); c.strokeStyle = 'rgba(190,220,255,.5)'; c.lineWidth = 7; c.lineCap = 'round';
    for (let i = 0; i < 46; i++) { const px = rnd(i) * 1080, y = (rnd(i + 50) * 2100 + k * (1500 + rnd(i + 9) * 500)) % 2100 - 100; c.beginPath(); c.moveTo(px, y); c.lineTo(px - 12, y + 62); c.stroke(); } c.restore();
    c.save(); screen(); c.beginPath(); c.rect(x, 0, Math.max(0, W - x), H); c.clip();
    for (let i = 0; i < 54; i++) { const px = rnd(i + 7) * 1080 + Math.sin(k * 3 + i) * 20, y = (rnd(i + 90) * 2000 + k * (330 + rnd(i + 3) * 260)) % 2000 - 60; c.save(); c.translate(px, y); c.rotate(k * 4 + i); c.fillStyle = ['#fff', '#6243E0', '#FFF04A', '#2CD57A'][i % 4]; c.fillRect(-15, -8, 30, 16 * Math.abs(Math.cos(k * 5 + i))); c.restore(); } c.restore();
  }
  function wonLost(k, x, p) {                         // the word follows its side: centred when that side fills the frame
    const wide = x < 60 ? 1 : 0, wl = x > W - 60 ? 1 : 0;
    if (x > 380) label('LOST', wl ? 540 : 262, wl ? 385 : 330, wl ? 215 : 160, '#CFE2FF', p, -.04); if (x < 700) label('WON', wide ? 540 : 806, wide ? 385 : 330, wide ? 225 : 160, '#FFF04A', p, .04);
  }
  const scenes = {
    split(k, d, q) {                                  // the first second is the whole story: one man, half winner, half loser
      const w = q('won') - .12, l = q('lost') - .12, m = q('same') - .08, e = q('even') - .1, sh = q('scored') - .02;
      const x = kf(k, [[0, 540], [w, 540], [w + .2, -6, 'out'], [l, -6], [l + .2, W + 6, 'out'], [m, W + 6], [m + .3, 540, 'out']]);
      const hit = Math.exp(-Math.max(0, k - w) * 7) * (k > w) + Math.exp(-Math.max(0, k - l) * 7) * (k > l) + .6 * Math.exp(-Math.max(0, k - m) * 7) * (k > m);
      panel(0, x, NETS.bg, k); panel(x, W, SIX.bg, k); moods(k, x);
      cam(44, kf(k, [[0, -520], [w, -520], [w + .2, -568, 'out'], [m, -568], [m + .3, -520, 'out']]), kf(k, [[0, 1.0], [w, 1.03, 'lin'], [w + .2, 1.2, 'out'], [l, 1.24, 'lin'], [l + .2, 1.2], [m, 1.24, 'lin'], [m + .3, 1.02, 'out'], [e, 1.04, 'lin'], [e + .35, .94, 'out'], [d, .97, 'lin']]) + hit * .07, Math.sin(k * 70) * .012 * hit);
      const F1 = .48, sw = sh + F1, hp = pr(k, e, .32, 'back');
      if (hp > 0) { sideHoop(-330 - 330 * (1 - hp), -930, .62, true, k, sw); sideHoop(378 + 330 * (1 - hp), -930, .62, false, k, sw); }
      shadow(24, 6, 190); const up = k > sh, cel = k > sw + .1;
      seam(x, T => both(k, T, { hip: [0, kf(k, [[sh - .2, 0], [sh - .02, 46], [sh + .14, -10, 'out'], [sh + .4, 0]])], hN: up ? [-214, -690] : [-214, -548 + bob(k)], hF: up ? [262, -690] : [262, -548 + bob(k)], hr: Math.sin(k * 2) * 3 + hit * Math.sin(k * 60) * 5, f: cel ? { mouth: 'smile', brow: .8 } : half(T) }));
      const tgt = [[-330, -938], [378, -938]];
      BALLS.forEach((b, i) => { let p = [b[0], b[1] + bob(k)]; if (k > sh) p = k < sw ? flight(k - sh, b, tgt[i], F1, 170) : [tgt[i][0], tgt[i][1] + (k - sw) * 420 + (k - sw) ** 2 * 900]; ball(...p, mix(58, 36, clamp((k - sh) / F1)), (i ? 1 : -1) * Math.max(0, k - sh) * 7); });
      if (hp > .5) { sideRim(-330, -930, .62); sideRim(378, -930, .62); }
      seamLine(x); const out = 1 - pr(k, e - .1, .16);
      wonLost(k, x, out);
    },

    techs(k, d, q) {
      const t2 = q('A') - .08;
      if (k < t2) {
        cam(0, -640, kf(k, [[0, .84], [t2, .92, 'lin']])); arena(k, { flash: 1 }); board(0, -1010, 760, 400, 'NOVEMBER', '1978', C.led, 32, 1);
        const j = Math.abs(Math.sin(k * 4.2)); for (const x of [-215, 215]) shadow(x, 6, 140);
        player({ ...NETS, x: -235, s: .86, hN: [-60, -380], hF: [120, -430 + j * 26], lean: 12, hip: [0, 40], fN: [-80, 0], fF: [70, -14], f: F({ look: [.9, 0], mouth: 'flat', brow: .2, browIn: -.8 }) }, k);
        player({ ...SIX, x: 235, s: .86, flip: 1, hN: [-60, -380], hF: [120, -430], lean: 12, hip: [0, 40], fN: [-80, 0], fF: [70, -14], seed: 2, skin: '#C98A5E', skin2: '#A2663E', f: { look: [.9, 0], mouth: 'flat', browIn: -.8, hairc: '#3A1D10', stache: false } }, k);
        ball(0, -90 - j * 330, 52, k * 5);
      } else {
        const u = k - t2, a = q('three') - .05 - t2, l = q('limit') - .1 - t2, w = q('two') - .06 - t2, sc = Math.exp(-Math.abs(u - w) * 9) * (u > w ? 1 : 0);
        cam(30 + Math.sin(u * 80) * 12 * sc, -520, kf(u, [[0, 1.0], [d - t2, 1.05, 'lin']])); arena(k); for (const x of [-300, 80, 322]) shadow(x, 6, 135);
        const steam = x => { for (let i = 0; i < 5; i++) { const p = (k * 1.4 + i / 5) % 1; K.ctx.fillStyle = `rgba(255,255,255,${.6 * (1 - p)})`; K.ctx.beginPath(); K.ctx.arc(x + (i % 2 ? 78 : -78) + (i % 2 ? 60 : -60) * p, -600 - p * 90, 14 + p * 22, 0, 7); K.ctx.fill(); } };
        const tp = pr(u, .1, .25, 'back');           // the referee makes the T
        player({ x: -300, s: .84, c1: '#F4F1EA', c2: '#D8D2C6', trim: INK, stripes: 'rgba(24,18,34,.92)', skin: '#E0A578', skin2: '#B87A50', hN: [mix(-70, 62, tp), mix(-330, -548, tp)], hF: [mix(90, 76, tp), mix(-330, -606, tp)], ed: -1, eF: 1, lean: 3, seed: 4, f: { look: [.9, -.1], mouth: u > .4 ? 'open' : 'flat', browIn: -1, brow: .1, hairc: '#77706A', stache: false } }, k);
        { const c = K.ctx; if (tp > .6) { c.save(); c.translate(-300 + 64 * .84, -590 * .84); c.lineCap = 'round'; for (const [col, lw] of [[INK, 48], ['#E0A578', 32]]) { c.strokeStyle = col; c.lineWidth = lw; c.beginPath(); c.moveTo(-52, -34); c.lineTo(58, -34); c.moveTo(3, -30); c.lineTo(3, 46); c.stroke(); } c.restore(); } }
        steam(322); player({ x: 322, s: .84, flip: 1, c1: '#4A4560', c2: '#35304A', trim: '#E9E4F5', skin: '#E0A578', skin2: '#B87A50', hN: [-130, -430 + Math.sin(k * 16) * 14], hF: [130, -560 + Math.sin(k * 14) * 20], seed: 6, hr: Math.sin(k * 18) * 3, f: { look: [.8, 0], mouth: 'open', browIn: -1.3, brow: 0, blush: .8, hairc: '#5A3218' } }, k);
        steam(76); player({ ...NETS, x: 76, s: .84, flip: 1, skin: '#7A452A', skin2: '#5C321D', hN: [-120, -470 + Math.sin(k * 15) * 14], hF: [140, -500 + Math.sin(k * 17) * 18], seed: 3, hr: Math.sin(k * 17 + 1) * 3, f: { look: [.8, 0], mouth: 'open', browIn: -1.3, brow: 0, blush: .5 } }, k);
        for (const [gx, n] of [[72, 0], [322, 1]]) for (let i = 0; i < 3; i++) {
          const p = pr(u, a + i * .2 + n * .08, .22, 'back'); if (p <= 0) continue; const bad = i === 2 && u > w, c = K.ctx; c.save(); c.translate(gx + (i - 1) * 66, -812 - (i === 1 ? 12 : 0)); c.rotate((i - 1) * .1); c.scale(p * (bad ? .92 : .76), p * (bad ? .92 : .76));
          rr(-42, -58, 84, 116, 14); c.fillStyle = bad ? C.bad : '#FFD23A'; c.strokeStyle = INK; c.lineWidth = 14; c.stroke(); c.fill(); text('T', 0, 30, 84, bad ? '#fff' : INK, { sw: 0 }); c.restore();
        }
        if (u > l) stamp('MAX 2', 540, 300, 118, C.bad, u - l);
      }
    },

    erase(k, d, q) {
      const e0 = q('erases') - .1, e1 = q('ending') + .3, r = q('replay') - .1, m0 = q('More') - .1;
      if (k < m0) {
        const u = pr(k, e0, e1 - e0, 'sine'), gone = k > e1 + .12, ex = mix(-520, 540, u) + Math.sin(k * 34) * 16 * (u > 0 && u < 1 ? 1 : 0), c = K.ctx;
        cam(0, -640, kf(k, [[0, .9], [m0, .95, 'lin']])); arena(k); const y = -960;
        board(0, y, 860, 420, gone ? '3RD QUARTER' : null, ' ', C.led, 19);
        if (!gone) { c.save(); c.beginPath(); c.rect(mix(-430, 440, u), y - 210, 900, 420); c.clip(); board(0, y, 860, 420, 'FINAL SCORE', '137-133', C.led, 19); c.restore(); }
        else { const f = k - e1 - .12, bl = f < .4 ? (Math.floor(f * 14) % 2) : 1; if (bl) board(0, y, 860, 420, '3RD QUARTER', '5:50', C.good, 34, 1); }
        if (u > 0 && u < 1) { for (let i = 0; i < 26; i++) { const p = (k * 1.5 + rnd(i)) % 1, x = ex - 40 - rnd(i + 8) * 200; c.fillStyle = i % 2 ? '#FFB23A' : '#FF9CA8'; c.save(); c.translate(x, y + 150 + p * p * 700); c.rotate(p * 9 + i); c.fillRect(-9, -5, 18, 10); c.restore(); } c.save(); c.translate(ex, y + 20); c.rotate(.2 + Math.sin(k * 34) * .05); rr(-90, -210, 180, 420, 30); c.lineWidth = 22; c.strokeStyle = INK; c.stroke(); c.fillStyle = '#FF9CA8'; c.fill(); rr(-90, -210, 180, 235, 30); c.fillStyle = '#4C8DFF'; c.fill(); c.fillStyle = 'rgba(255,255,255,.25)'; c.fillRect(-66, -190, 26, 380); c.restore(); }
        for (const x of [-190, 190]) shadow(x, 6, 120); const lk = clamp(ex / 500, -1, 1);
        player({ ...NETS, x: -200, s: .66, hN: [-90, -340], hF: [150, -640], eF: -1, seed: 1, skin: '#7A452A', skin2: '#5C321D', hr: -12, f: { look: [lk, -1], mouth: 'open', brow: 1 } }, k);
        player({ ...SIX, x: 200, s: .66, flip: 1, hN: [-150, -700], hF: [80, -340], seed: 5, skin: '#C98A5E', skin2: '#A2663E', hr: -12, f: { look: [-lk, -1], mouth: 'open', brow: 1, hairc: '#3A1D10', stache: false } }, k);
        if (k > r) stamp('REPLAY', 540, 760, 150, '#FFD23A', k - r);
      } else {
        const u = k - m0, end = q('later') - .05 - m0, M = ['NOV', 'DEC', 'JAN', 'FEB', 'MAR'], Y = ['1978', '1978', '1979', '1979', '1979'], pos = clamp(u / end, 0, 1) * 4, n = Math.min(4, Math.floor(pos + 1e-6)), fr = n >= 4 ? 0 : pos - n, c = K.ctx;
        panel(0, W, ['#5A35C9', '#160A44'], k); cam(0, 0, kf(u, [[0, .98], [d - m0, 1.05, 'lin']]), Math.sin(u * 20) * .006 * (u < end ? 1 : 0));
        const page = (i, last) => { rr(-300, -330, 600, 700, 30); c.fillStyle = '#FFF6E2'; c.fill(); c.save(); c.beginPath(); c.roundRect(-300, -330, 600, 700, 30); c.clip(); c.fillStyle = last ? C.hi : '#E2413B'; c.fillRect(-300, -330, 600, 190); c.restore(); text(Y[i], 0, -190, 120, '#fff', { sw: 0 }); text(M[i], 0, 190, 280, INK, { sw: 0 }); };
        c.save(); c.translate(0, -20); rr(-322, -352, 644, 756, 40); c.fillStyle = INK; c.fill(); page(Math.min(4, n + 1), n + 1 >= 4); if (n < 4 || fr > 0) { c.save(); c.translate(fr * fr * 900, -fr * 260); c.rotate(fr * .7); c.globalAlpha = 1; page(n, n >= 4); c.restore(); }
        for (const x of [-170, 170]) { rr(x - 20, -400, 40, 110, 20); c.fillStyle = '#C9C3DA'; c.strokeStyle = INK; c.lineWidth = 12; c.stroke(); c.fill(); } c.restore();
      }
    },

    trade(k, d, q) {
      const j0 = q('traded') + .28, j1 = q('Sixers') - .02, st = q('traded') - .05, nm = q('Eric') - .1;
      panel(0, 540, NETS.bg, k); panel(540, W, SIX.bg, k); cam(0, -560, .86);
      const u = clamp((k - j0) / (j1 - j0)), x = mix(-300, 290, u), y = -230 * 4 * u * (1 - u), air = u > 0 && u < 1, land = k > j1 ? Math.exp(-(k - j1) * 6) : 0, cr = kf(k, [[j0 - .3, 0], [j0 - .06, 70], [j0 + .08, -8, 'out']]);
      shadow(x, 6, 170 * (1 + y / 900), .42);
      seam(540, T => player({ ...T, x, y, hip: [0, cr + land * 60], lean: air ? 8 : 0, fN: air ? [-90, -90] : [-52, 0], fF: air ? [90, -110] : [46, -14], hN: air ? [-190, -760] : k > j1 ? [-150, -470] : [-70, -330], hF: air ? [190, -790] : k > j1 ? [180, -480] : [96, -340], ed: air ? 1 : -1, eF: air ? -1 : 1, hr: air ? -8 : 0, f: F({ look: [k < st ? 0 : k < j1 ? .9 : 0, k > st && k < j0 ? -.3 : 0], mouth: k < st ? 'flat' : k < j1 + .15 ? 'open' : 'smile', brow: k > st ? 1 : .2 }) }, k));
      if (k > j1) for (let i = 0; i < 14; i++) { const p = k - j1, s = i % 2 ? 1 : -1, c = K.ctx; c.fillStyle = `rgba(255,255,255,${Math.max(0, .55 - p)})`; c.beginPath(); c.arc(x + s * (60 + rnd(i) * 80 + p * 320), -10 - rnd(i + 4) * 40 - p * 40, 18 + p * 50, 0, 7); c.fill(); }
      seamLine(540); label('NETS', 262, 320, 128, '#fff', 1 - .12 * u); label('SIXERS', 800, 320, 128, '#fff', 1 + land * .25);
      if (k < j0 + .1) label('ERIC MONEY', 280, 440, 78, '#FFD23A', pr(k, nm, .25, 'back')); stamp('TRADED', 540, 1060, 150, C.bad, k > j1 + .25 ? 0 : k - st);
    },

    resume(k, d, q) {
      const s0 = q('game') - .05, m = q('now') - .05, a = q('Money') - .05, h = q('other') - .15;
      cam(kf(k, [[0, -40], [m, -40], [a + .1, 10]]), -640, kf(k, [[0, .84], [m, .92, 'lin'], [a + .1, .9]])); arena(k, { flash: k < 1 });
      const sec = 50 - Math.max(0, Math.floor((k - s0) * 1.0 + 1e-6) + (k > s0 ? 1 : 0)); board(10, -1100, 700, 350, k < q('third') - .1 ? 'MARCH 1979' : '3RD QUARTER', '5:' + sec, k > s0 ? C.good : C.led, 30, 1);
      for (const x of k > m ? [-310, -70, 290] : [-310, -70]) shadow(x, 6, 140);
      const lost = k > h, st = { hip: [0, 46], lean: 14, fN: [-88, 0], fF: [76, -14] }, c = K.ctx;
      player({ ...NETS, x: -320, s: .86, ...(lost ? {} : st), hN: lost ? [-130, -470] : [-70, -400], hF: lost ? [150, -470] : [130, -470 + Math.sin(k * 6) * 14], ed: lost ? -1 : 1, eF: 1, seed: 1, skin: '#7A452A', skin2: '#5C321D', f: { look: [.9, 0], mouth: lost ? 'wobble' : 'flat', brow: lost ? 1 : 0, browIn: lost ? 0 : -.8 } }, k);
      player({ ...NETS, x: -75, s: .86, ...(lost ? {} : st), hN: [-70, -400], hF: lost ? [170, -540] : [130, -450 + Math.sin(k * 6 + 1) * 14], seed: 5, skin: '#E0A578', skin2: '#B87A50', f: { look: [.9, 0], mouth: lost ? 'open' : 'flat', brow: lost ? 1 : 0, browIn: lost ? 0 : -.8, hairc: '#5A3218', stache: false } }, k);
      const e = pr(k, m, a - m + .1, 'out'), X = mix(860, 280, e), b = Math.abs(Math.sin(k * 5.2));
      if (e > 0) { player({ ...SIX, x: X, s: .86, flip: 1, hip: [0, 24], lean: 8, hN: [-60, -350], hF: [170, -330 - b * 70], f: F({ look: [.8, 0], mouth: 'smile', brow: .7, lid: .2 }) }, k); ball(X - 150, -46 - b * 215, 48, k * 5); }
      if (lost) [[-320, 0], [-75, .12]].forEach(([x, dl]) => { const p = pr(k, h + dl, .25, 'back'); if (p > 0) { c.save(); c.translate(x + 10, -742 + Math.sin(k * 6 + x) * 8); c.scale(p, p); text('?', 0, 0, 130, '#FFD23A', { sw: 26 }); c.restore(); } });
    },

    box(k, d, q) {
      const n1 = q('23') - .05, n2 = q('4') - .05, e = q('Sixers') - .1, c = K.ctx; panel(0, W, ['#5A35C9', '#160A44'], k); cam(10, 0, kf(k, [[0, .96], [d, 1.03, 'lin']]), -.015);
      const y0 = 900 * (1 - pr(k, -.14, .36, 'out')); c.save(); c.translate(0, y0);
      rr(-412, -462, 824, 960, 18); c.fillStyle = 'rgba(10,4,36,.55)'; c.fill(); rr(-400, -480, 800, 960, 14); c.lineWidth = 16; c.strokeStyle = INK; c.stroke(); c.fillStyle = '#FFF6E2'; c.fill();
      text('OFFICIAL BOX SCORE', 0, -372, 86, INK, { sw: 0 }); text('NOV 8, 1978  /  MAR 23, 1979', 0, -300, 46, '#7A5230', { sw: 0, font: 'HoopsText' }); c.fillStyle = INK; c.fillRect(-350, -262, 700, 8);
      [[NETS, 'NETS', 23, n1, -90], [SIX, 'SIXERS', 4, n2, 240]].forEach(([T, nm, v, at, y]) => {
        const p = pr(k, at, .3, 'out'); if (p > 0) { c.globalAlpha = .9; c.fillStyle = '#FFE27A'; c.fillRect(-370, y - 128, 740 * p, 250); c.globalAlpha = 1; }
        c.save(); c.beginPath(); c.arc(-262, y - 6, 92, 0, 7); c.fillStyle = T.bg[0]; c.fill(); c.lineWidth = 12; c.strokeStyle = INK; c.stroke(); c.clip(); c.translate(-268, y + 424); c.scale(.6, .6); player({ ...T, hN: [-90, -330], hF: [96, -340], f: F({ look: [k > at ? .8 : 0, 0], mouth: k > at ? 'smile' : 'flat', brow: k > at ? .7 : .2 }) }, k); c.restore();
        text('E. MONEY', -140, y - 14, 80, INK, { sw: 0, align: 'left' }); text(nm, -140, y + 62, 62, T.c2, { sw: 0, align: 'left', font: 'HoopsText' });
        if (p > 0) { const z = pr(k, at, .25, 'back'); c.save(); c.translate(262, y + 66); c.scale(z, z); text(String(Math.round(v * pr(k, at, .4, 'out'))), 0, 0, 190, INK, { sw: 0 }); c.restore(); }
      });
      c.fillStyle = 'rgba(18,10,36,.25)'; c.fillRect(-350, 72, 700, 5); c.restore(); if (k > e) stamp('SAME MAN', 610, 826, 104, C.bad, k - e, -.06);
    },

    verdict(k, d, q) {
      const t2 = q('Sixers') - .18, c = K.ctx;
      if (k < t2) {
        cam(24, -560, kf(k, [[0, .96], [t2, 1.03, 'lin']]), wob(k, 2) * .004); arena(k, { flash: 1 }); const g = c.createRadialGradient(24, -480, 60, 24, -480, 760); g.addColorStop(0, 'rgba(255,210,58,.65)'); g.addColorStop(1, 'rgba(255,210,58,0)'); c.fillStyle = g; c.fillRect(-900, -1400, 1900, 1800);
        shadow(24, 6, 180); const j = Math.abs(Math.sin(k * 6)) * 20; seam(540, T => player({ ...T, y: -j, hN: [-168, -806], hF: [196, -800], ed: 1, eF: -1, hr: -5, f: F({ mouth: 'smile', brow: .8, look: [0, -.2] }) }, k));
        for (let i = 0; i < 40; i++) { const y = -1300 + ((rnd(i) * 1500 + k * (260 + rnd(i + 3) * 200)) % 1500), x = -520 + rnd(i + 9) * 1080; c.save(); c.translate(x, y); c.rotate(k * 4 + i); c.fillStyle = [C.hi, '#fff', '#8E6BFF', '#FFD23A'][i % 4]; c.fillRect(-11, -6, 22, 12 * Math.abs(Math.cos(k * 5 + i))); c.restore(); }
        label('1 OF 1', 540, 370, 170, '#FFD23A', pr(k, q('only') - .05, .3, 'back'));
      } else {
        const u = k - t2, w = q('won') - .05, l1 = q('win') - .05, l2 = q('lose') - .05, a = q('So') - .1, z = d - .42; panel(0, 540, NETS.bg, k); panel(540, W, SIX.bg, k); if (k > z) moods(k, 540);
        cam(44, -520, kf(k, [[t2, 1.1], [z, 1.04, 'lin'], [d, 1.0]])); shadow(24, 6, 190);
        const lx = kf(k, [[a, 0], [l1, .9], [l2 - .1, .9], [l2 + .05, -.9], [z, -.9], [z + .15, 0]]);
        seam(540, T => player({ ...T, hN: [-214, -548 + bob(k)], hF: [262, -548 + bob(k)], ed: -1, eF: 1, hr: lx * 5, f: F(k > z ? { ...half(T) } : { look: [lx, 0], mouth: k > a ? 'wobble' : 'smile', brow: k > a ? 1 : .5, browIn: k > a ? .6 : 0 }) }, k)); BALLS.forEach(b => ball(b[0], b[1] + bob(k), 58, 0)); seamLine(540);
        const s1 = 1 + .14 * pr(k, l2, .2, 'back') * (k < z ? 1 : 0), s2 = 1 + .14 * pr(k, l1, .2, 'back') * (1 - pr(k, l2 - .05, .1)), n = 1 - pr(k, z, .15);
        label('LOST', 262, 330, 160, '#CFE2FF', pr(u, .1, .25, 'back') * s1, -.04); label('WON', 806, 330, 160, '#FFF04A', pr(k, w, .25, 'back') * s2, .04); label('117', 262, 460, 100, '#CFE2FF', pr(u, .2, .25, 'back') * n); label('123', 806, 460, 100, '#FFF3C8', pr(k, w + .1, .25, 'back') * n);
      }
    }
  };
  return { scenes, noVig: ['split', 'trade', 'verdict'] };
});
