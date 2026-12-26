"""Hosts and channel art for the ten channels planned on 26 Dec 2026 (business, chess, games, celebrities, politics).

    python pipeline/more_art.py <outdir> [id ...]     # avatar (800x800), banner (2560x1440) and host (640x640, clear) PNG

Same drawing helpers as sports_art.py, one new character per channel. Everything is original: no game character, no
publisher or team logo, no real person. Fonts are open licence, in assets/sports/fonts.
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sports_art as A  # noqa: E402
from sports_art import P, brow, coat, crowd, eye, lights, rays, shade  # noqa: E402

CH = {
    "celebrity": dict(name=["Star", "Receipts"], tag="Celebrity news with the receipts", font="limelight", fs=[150, 150],
                      bg="#C2186B", bg2="#3A0424", hi="#FFD25A", txt="#FFF5E8", ink="#1C0614", dy=446, sc=.98),
    "politics": dict(name=["Red", "Phone"], tag="World politics in under a minute", font="staatliches", fs=[190, 190],
                     bg="#1F3B73", bg2="#060F26", hi="#FF5147", txt="#F6F1E4", ink="#070B18", dy=432, sc=.86),
    "business": dict(name=["Billion", "Oops"], tag="The mistakes behind the brands you know", font="titan-one", fs=[176, 176],
                     bg="#0E8C7F", bg2="#04302D", hi="#FFD23F", txt="#FFFFFF", ink="#07201E", dy=440, sc=1.0),
    "chess": dict(name=["Mad", "Rook"], tag="Chess is quiet. Chess players are not", font="cinzel", fs=[180, 180],
                  bg="#8A4B22", bg2="#1E0D05", hi="#F5C55B", txt="#FFF3DC", ink="#160A05", dy=440, sc=.98),
    "fortnite": dict(name=["Storm", "Circle"], tag="True stories from inside the storm", font="bangers", fs=[190, 190],
                     bg="#A4DB1A", bg2="#23440A", hi="#C28BFF", txt="#FFFFFF", ink="#150A2B", dy=430, sc=1.0),
    "lol": dict(name=["Jungle", "Diff"], tag="True esports stories from the bushes", font="luckiest-guy", fs=[184, 184],
                bg="#E0A126", bg2="#4A2A04", hi="#A8E85C", txt="#FFF9E6", ink="#142008", dy=460, sc=.98),
    "cs2": dict(name=["Eco", "Round"], tag="The comebacks nobody believed", font="black-ops-one", fs=[176, 176],
                bg="#E37B22", bg2="#3F1A04", hi="#FFE2A8", txt="#FFFFFF", ink="#17110C", dy=436, sc=.98),
    "valorant": dict(name=["One", "Tap"], tag="One shot. One crazy true story", font="russo-one", fs=[180, 180],
                     bg="#2B2F4A", bg2="#080A14", hi="#FF5FA8", txt="#FFFFFF", ink="#0A0B16", dy=440, sc=1.02),
    "sportsgames": dict(name=["Broken", "Controller"], tag="Sports games gone wrong", font="pixelify-sans", fs=[176, 176],
                        bg="#FF4A2E", bg2="#4E0B05", hi="#3DE8FF", txt="#FFFFFF", ink="#190508", dy=420, sc=.98),
    "dota2": dict(name=["Buyback", "Ghost"], tag="True stories back from the dead", font="new-rocker", fs=[176, 176],
                  bg="#6E1620", bg2="#170307", hi="#FFC83D", txt="#F4FFF9", ink="#120509", dy=446, sc=.98),
}
STAR = lambda cx, cy, R, r, rot=-90, n=5: P([(cx + (R if i % 2 == 0 else r) * math.cos(math.radians(rot + i * 180 / n)),
                                             cy + (R if i % 2 == 0 else r) * math.sin(math.radians(rot + i * 180 / n))) for i in range(2 * n)])


def grad(uid, stops, x2=0, y2=1):
    return f'<linearGradient id="{uid}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + "</linearGradient>"


def celebrity(u="ce", body=True):
    ink = CH["celebrity"]["ink"]
    s = ""
    if body:     # gold posts and a velvet rope behind
        for x in (-330, 330):
            s += f'<rect x="{x - 15}" y="70" width="30" height="500" fill="#E9A92B" stroke="{ink}" stroke-width="11"/><circle cx="{x}" cy="52" r="34" fill="#FFD25A" stroke="{ink}" stroke-width="11"/>'
        s += f'<path d="M-330,120 C-250,330 250,330 330,120" fill="none" stroke="{ink}" stroke-width="54"/><path d="M-330,120 C-250,330 250,330 330,120" fill="none" stroke="#8E0D33" stroke-width="32"/>'
    top = "".join(f" L{-212 + i * 38.5:.0f},{-352 if i % 2 else -316}" for i in range(1, 12))
    paper = f"M-212,-316{top} C226,-160 200,60 218,240 L212,600 L-222,600 C-206,380 -226,120 -212,-316Z"
    s += f'<g transform="rotate(-3)"><clipPath id="{u}p"><path d="{paper}"/></clipPath><path d="{paper}" fill="#FFFBF0" stroke="{ink}" stroke-width="14" stroke-linejoin="round"/>'
    s += f'<g clip-path="url(#{u}p)"><path d="M120,-360 H260 V620 H150 C190,300 150,0 120,-360Z" fill="#D9C7B4" opacity=".55"/><path d="M-212,-300 C-196,-60 -200,200 -206,600 L-184,600 C-176,200 -172,-60 -190,-300Z" fill="#fff"/>'
    s += f'<text x="2" y="-226" text-anchor="middle" font-family="limelight" font-size="66" letter-spacing="5" fill="#C2186B">RECEIPT</text>'
    for i, (a, b) in enumerate((("RUMORS", "0"), ("FACTS", "100%"))):
        y = 206 + i * 56
        s += f'<text x="-172" y="{y}" font-family="barlow-condensed" font-weight="700" font-size="50" fill="{ink}">{a}</text><text x="176" y="{y}" text-anchor="end" font-family="barlow-condensed" font-weight="700" font-size="50" fill="{ink}">{b}</text>'
        s += f'<path d="M{-14 if i == 0 else -40},{y - 6} H{136 if i == 0 else 80}" stroke="{ink}" stroke-width="5" stroke-dasharray="5 13"/>'
    s += "".join(f'<rect x="{-172 + i * 14}" y="292" width="{(4, 9, 6, 11)[i * 7 % 4]}" height="96" fill="{ink}"/>' for i in range(25)) + "</g>"
    s += brow(-190, -168, -44, -182, 22, 26, "#3A1326") + brow(44, -190, 196, -196, 34, 26, "#3A1326")
    s += f'<path d="M-30,-58 C-12,-78 12,-78 30,-58" fill="none" stroke="{ink}" stroke-width="30"/><path d="M-30,-58 C-12,-78 12,-78 30,-58" fill="none" stroke="#FFC93C" stroke-width="12"/>'
    for i, x in enumerate((-110, 110)):
        s += (f'<path d="{STAR(x, -52, 142, 82)}" fill="#FFC93C" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/>'
              f'<clipPath id="{u}s{i}"><path d="{STAR(x, -52, 106, 62)}"/></clipPath><path d="{STAR(x, -52, 106, 62)}" fill="#2A0F3C" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
              f'<g clip-path="url(#{u}s{i})"><path d="M{x - 120},20 L{x + 20},-170 L{x + 58},-170 L{x - 82},20Z" fill="#fff" opacity=".28"/><path d="M{x - 60},20 L{x + 80},-170 L{x + 94},-170 L{x - 46},20Z" fill="#fff" opacity=".2"/><ellipse cx="{x}" cy="26" rx="120" ry="44" fill="#FF5FA8" opacity=".55"/></g>')
    m = "M-78,92 C-30,110 40,104 96,62 C96,124 48,154 4,152 C-38,150 -66,128 -78,92Z"
    s += (f'<clipPath id="{u}m"><path d="{m}"/></clipPath><path d="{m}" fill="#6B0E2A" stroke="{ink}" stroke-width="12" stroke-linejoin="round"/><g clip-path="url(#{u}m)"><path d="M-90,80 C-20,130 50,124 110,56 L110,40 L-90,60Z" fill="#fff"/><rect x="26" y="80" width="26" height="40" fill="#FFC93C"/></g>'
          f'<path d="M88,54 q20,0 24,20" stroke="{ink}" stroke-width="11" fill="none" stroke-linecap="round"/></g>')
    return s


def politics(u="po", body=True):
    ink = CH["politics"]["ink"]
    s = ""
    if body:     # a lectern with two microphones
        s += f'<path d="M-330,368 L330,368 L300,640 L-300,640Z" fill="#6E4425" stroke="{ink}" stroke-width="13"/><path d="M-372,322 H372 V384 H-372Z" fill="#8F5A30" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/>'
    base = "M-160,-176 C-200,-176 -214,-148 -222,-104 L-284,262 C-292,318 -262,346 -208,346 L208,346 C262,346 292,318 284,262 L222,-104 C214,-148 200,-176 160,-176Z"
    s += f'<g transform="rotate(3)"><clipPath id="{u}c"><path d="{base}"/></clipPath>{grad(u + "g", [(0, "#FF5B4E"), (.5, "#E2261F"), (1, "#9C0D12")])}<path d="{base}" fill="url(#{u}g)" stroke="{ink}" stroke-width="15"/>'
    s += f'<g clip-path="url(#{u}c)"><path d="M-206,-130 C-232,40 -258,160 -266,300" stroke="#fff" stroke-width="26" opacity=".35" fill="none" stroke-linecap="round"/><path d="M160,-190 L320,360 L160,360 C214,180 200,0 160,-190Z" fill="#5E0509" opacity=".45"/></g>'
    # dial, the mouth sits in its middle
    s += f'<circle cx="4" cy="184" r="140" fill="{ink}"/><circle cx="4" cy="184" r="128" fill="#F7EBD3"/>'
    s += "".join(f'<circle cx="{4 + 98 * math.cos(math.radians(-60 - i * 30)):.0f}" cy="{184 + 98 * math.sin(math.radians(-60 - i * 30)):.0f}" r="20" fill="#2B0A0C" stroke="#B98A54" stroke-width="5"/>' for i in range(10))
    s += (f'<circle cx="4" cy="184" r="66" fill="#fff" stroke="{ink}" stroke-width="9"/><path d="M-28,168 C-8,156 18,156 38,168 C40,210 26,226 5,226 C-16,226 -30,208 -28,168Z" fill="#5A0B12" stroke="{ink}" stroke-width="9" stroke-linejoin="round"/>'
          f'<path d="M-14,212 C-4,198 14,198 24,212 C14,226 -4,226 -14,212Z" fill="#F0616A"/><path d="M112,250 l34,26" stroke="#E8E8EE" stroke-width="13" stroke-linecap="round"/>')
    s += eye(-88, -36, 68, 78, (.3, .05), .0, ink, "#1F5FBF", uid=u + "l", pr=.44) + eye(92, -36, 68, 78, (.2, .05), .0, ink, "#1F5FBF", uid=u + "r", pr=.44)
    s += brow(-172, -128, -38, -152, 14, 24, "#4A0508") + brow(38, -152, 178, -126, 14, 24, "#4A0508")
    # the handset, jumping off its hook, and the curly cord
    cord = "M296,-250 " + " ".join(f"c 46,{6 + i % 2 * 4} 46,50 6,50 c -34,0 -34,-26 6,-20" for i in range(12))
    s += f'<path d="{cord}" fill="none" stroke="{ink}" stroke-width="27" stroke-linecap="round"/><path d="{cord}" fill="none" stroke="#E2261F" stroke-width="12" stroke-linecap="round"/>'
    h = "M-330,-196 C-352,-300 -250,-398 0,-398 C250,-398 352,-300 330,-196 C326,-164 298,-156 256,-160 L186,-168 C156,-172 146,-194 150,-226 C120,-262 -120,-262 -150,-226 C-146,-194 -156,-172 -186,-168 L-256,-160 C-298,-156 -326,-164 -330,-196Z"
    s += (f'<g transform="translate(0,-34) rotate(-8)"><path d="{h}" fill="url(#{u}g)" stroke="{ink}" stroke-width="15" stroke-linejoin="round"/><path d="M-282,-268 C-230,-352 -110,-366 0,-368 C70,-368 130,-360 176,-344" stroke="#fff" stroke-width="19" opacity=".5" fill="none" stroke-linecap="round"/>'
          f'<path d="M-320,-194 L-160,-206 M160,-206 L320,-194" stroke="#5E0509" stroke-width="11" stroke-linecap="round"/></g>')
    for a, b, c, d in ((-318, -330, -372, -374), (-352, -254, -418, -268), (318, -404, 366, -452), (250, -440, 268, -500), (-250, -392, -276, -450)):
        s += f'<path d="M{a},{b} L{c},{d}" stroke="#FFD23A" stroke-width="20" stroke-linecap="round"/>'
    return s + "</g>"


def business(u="bu", body=True):
    ink = CH["business"]["ink"]
    pk, dk = "#FF9DB2", "#D9607D"
    s = coat("#2A3350", "#151A2E", ink, "#3B4670", tie="#E3262F", y=196) if body else ""
    s += '<g transform="rotate(4)">'
    for sg in (-1, 1):
        s += f'<path d="M{sg * 96},-176 C{sg * 128},-318 {sg * 246},-330 {sg * 268},-300 C{sg * 292},-240 {sg * 270},-140 {sg * 214},-94Z" fill="{pk}" stroke="{ink}" stroke-width="14" stroke-linejoin="round"/><path d="M{sg * 150},-182 C{sg * 172},-262 {sg * 230},-282 {sg * 244},-266 C{sg * 252},-220 {sg * 236},-160 {sg * 204},-128Z" fill="{dk}"/>'
    # the coin going in, the slot
    s += (f'<g transform="translate(-6,-296) rotate(-14)"><circle r="92" fill="#E9A400" stroke="{ink}" stroke-width="13"/><circle r="70" fill="#FFD23F"/><text y="40" text-anchor="middle" font-family="titan-one" font-size="112" fill="#B87900">$</text><path d="M-54,-32 C-40,-58 -16,-68 8,-68" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round"/></g>')
    s += f'<clipPath id="{u}c"><ellipse rx="262" ry="226"/></clipPath><ellipse rx="262" ry="226" fill="{pk}" stroke="{ink}" stroke-width="15"/><g clip-path="url(#{u}c)">' + shade(u, '<ellipse rx="262" ry="226" fill="{fill}"/>', 0, 0, 262, dark=.38) + "</g>"
    s += f'<path d="M-96,-206 C-60,-222 60,-222 96,-206 L92,-184 C50,-198 -50,-198 -92,-184Z" fill="#4A1626" stroke="{ink}" stroke-width="10" stroke-linejoin="round"/>'
    # the crack and its plaster
    ck = "M70,-190 L104,-150 L84,-118 L132,-92 L122,-54 L176,-40"
    s += f'<path d="{ck}" fill="none" stroke="{ink}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/><path d="M104,-150 L140,-156 M132,-92 L166,-108 M84,-118 L58,-104" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    s += f'<g transform="translate(196,-86) rotate(-52)"><rect x="-62" y="-23" width="124" height="46" rx="22" fill="#F6D3A2" stroke="{ink}" stroke-width="9"/><rect x="-21" y="-23" width="42" height="46" fill="#FFF0D6"/><g fill="#C99A62"><circle cx="-8" cy="-8" r="3.5"/><circle cx="8" cy="-8" r="3.5"/><circle cx="-8" cy="8" r="3.5"/><circle cx="8" cy="8" r="3.5"/></g></g>'
    s += eye(-98, -30, 62, 74, (.2, -.35), .0, ink, "#0E8C7F", uid=u + "l", pr=.42) + eye(88, -26, 56, 66, (-.1, -.4), .0, ink, "#0E8C7F", uid=u + "r", pr=.42)
    s += brow(-170, -108, -48, -136, 14, 24, "#7A2238") + brow(38, -128, 122, -112, 12, 22, "#7A2238")
    s += f'<ellipse cx="0" cy="78" rx="112" ry="76" fill="#FFB9C8" stroke="{ink}" stroke-width="13"/><ellipse cx="-38" cy="76" rx="19" ry="30" fill="#8E2F49"/><ellipse cx="38" cy="76" rx="19" ry="30" fill="#8E2F49"/><path d="M-78,44 C-50,22 -10,18 20,20" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round" opacity=".8"/>'
    s += f'<path d="M-92,176 C-60,162 -44,190 -14,176 C14,164 30,190 60,176 C76,168 88,172 98,178" stroke="{ink}" stroke-width="13" fill="none" stroke-linecap="round"/>'
    s += '<path d="M-226,-96 C-250,-56 -248,-32 -226,-30 C-204,-32 -204,-58 -226,-96Z" fill="#8FE3FF" stroke="#0B3A5A" stroke-width="8"/>'
    return s + "</g>"


def chess(u="ch", body=True):
    ink = CH["chess"]["ink"]
    st, md, dk = "#F7E6C4", "#D9BC8A", "#8C6334"
    s = ""
    if body:
        s += f'<path d="M-420,600 C-400,380 -330,300 -200,236 L200,236 C330,300 400,380 420,600Z" fill="#5A2A82" stroke="{ink}" stroke-width="13"/><path d="M90,240 L200,236 C330,300 400,380 420,600 L190,600Z" fill="#351353" opacity=".8"/>'
    body_ = "M-186,-176 C-176,-20 -196,140 -238,300 L238,300 C196,140 176,-20 186,-176Z"
    s += f'<g transform="rotate(-4)"><clipPath id="{u}c"><path d="{body_}"/></clipPath><path d="{body_}" fill="{st}" stroke="{ink}" stroke-width="15" stroke-linejoin="round"/><g clip-path="url(#{u}c)"><path d="M96,-190 C120,0 130,160 170,320 L260,320 L220,-190Z" fill="{dk}" opacity=".42"/><path d="M-156,-170 C-150,0 -166,140 -200,300" stroke="#fff" stroke-width="22" opacity=".6" fill="none"/>'
    s += f'<path d="M-180,170 h90 v44 h-110 M60,196 h140 M-60,254 v-40 M120,196 v60" stroke="{md}" stroke-width="9" fill="none"/></g>'
    # crown with a broken corner
    cr = "M-246,-172 L-258,-352 L-168,-352 L-164,-286 L-62,-286 L-60,-352 L60,-352 L62,-286 L164,-286 L166,-318 L196,-300 L214,-330 L236,-286 L246,-172Z"
    s += f'<clipPath id="{u}k"><path d="{cr}"/></clipPath><path d="{cr}" fill="{st}" stroke="{ink}" stroke-width="15" stroke-linejoin="round"/><g clip-path="url(#{u}k)"><path d="M110,-370 H270 V-160 H130Z" fill="{dk}" opacity=".42"/><rect x="-262" y="-214" width="524" height="16" fill="{md}"/><path d="M-240,-340 L-232,-190" stroke="#fff" stroke-width="16" opacity=".7"/></g>'
    s += f'<path d="M-268,-186 H268 C284,-186 284,-134 268,-134 H-268 C-284,-134 -284,-186 -268,-186Z" fill="{md}" stroke="{ink}" stroke-width="14"/>'
    s += f'<path d="M206,-300 L186,-250 L210,-226 L196,-192" stroke="{ink}" stroke-width="10" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M150,-120 L122,-82 L146,-58" stroke="{ink}" stroke-width="9" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
    s += f'<g fill="{st}" stroke="{ink}" stroke-width="10" stroke-linejoin="round"><path d="M250,-380 l40,-14 l16,34 l-34,24Z"/><path d="M314,-318 l24,-6 l8,24 l-24,8Z"/></g>'
    s += eye(-78, -8, 60, 68, (.7, .05), .34, ink, "#5A2A82", lidc=md, tilt=8, uid=u + "l") + eye(76, -14, 64, 74, (.6, 0), .06, ink, "#5A2A82", lidc=md, uid=u + "r")
    s += brow(-154, -72, -22, -52, 10, 28, "#5B3A1A") + brow(24, -96, 152, -122, 30, 28, "#5B3A1A")
    s += f'<path d="M-66,116 C-20,142 44,136 90,88" stroke="{ink}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M80,82 q22,0 28,22" stroke="{ink}" stroke-width="11" fill="none" stroke-linecap="round"/>'
    if body:
        s += f'<path d="M-244,206 C-120,262 120,262 244,206 L262,280 C130,346 -130,346 -262,280Z" fill="#7B3FB0" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/><path d="M110,280 L196,262 L226,440 L150,470Z" fill="#7B3FB0" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/><path d="M128,330 l78,-16 M136,376 l78,-16" stroke="#F5C55B" stroke-width="13"/>'
    return s + "</g>"


def fortnite(u="fo", body=True):
    ink = CH["fortnite"]["ink"]
    s = ""
    ring = lambda up: (f'<path d="M-352,170 A352,96 0 0 {1 if up else 0} 352,170" fill="none" stroke="{ink}" stroke-width="54"/><path d="M-352,170 A352,96 0 0 {1 if up else 0} 352,170" fill="none" stroke="#6BE6FF" stroke-width="30"/>'
                       f'<path d="M-352,164 A352,96 0 0 {1 if up else 0} 352,164" fill="none" stroke="#fff" stroke-width="8" opacity=".8"/>')
    if body:
        s += ring(True)
    puffs = [(-196, 16, 118), (-150, -120, 112), (-20, -190, 138), (128, -132, 122), (204, 6, 116), (96, 92, 122), (-88, 98, 126), (0, -30, 200)]
    s += "".join(f'<circle cx="{x}" cy="{y}" r="{r + 13}" fill="{ink}"/>' for x, y, r in puffs)
    s += grad(u + "g", [(0, "#C79BFF"), (.45, "#8B45E8"), (1, "#4A1899")]).replace('x1="0"', 'gradientUnits="userSpaceOnUse" x1="0"').replace('y1="0"', 'y1="-330"').replace('y2="1"', 'y2="230"')
    s += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{u}g)"/>' for x, y, r in puffs)
    s += "".join(f'<path d="M{x - r * .62:.0f},{y - r * .42:.0f} A{r * .76:.0f},{r * .76:.0f} 0 0 1 {x + r * .1:.0f},{y - r * .76:.0f}" stroke="#fff" stroke-width="15" opacity=".5" fill="none" stroke-linecap="round"/>' for x, y, r in puffs[:4])
    s += eye(-86, -44, 70, 80, (.15, .05), .0, ink, "#19B8D8", uid=u + "l", pr=.42) + eye(90, -44, 70, 80, (0, .05), .0, ink, "#19B8D8", uid=u + "r", pr=.42)
    s += brow(-178, -156, -26, -100, 8, 36, "#2A0B55") + brow(26, -100, 184, -156, 8, 36, "#2A0B55")
    m = "M-112,62 C-50,82 50,82 116,56 C112,142 58,174 2,174 C-56,174 -104,144 -112,62Z"
    s += f'<clipPath id="{u}m"><path d="{m}"/></clipPath><path d="{m}" fill="#2B0A3E" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/><g clip-path="url(#{u}m)"><path d="M-120,40 H124 V92 C50,108 -50,108 -120,92Z" fill="#fff"/><ellipse cx="6" cy="176" rx="64" ry="34" fill="#FF6FA8"/></g>'
    if body:
        s += ring(False)
    for x, y, k in ((-236, 196, .9), (244, 188, .8), (0, 262, 1.15)):
        s += f'<g transform="translate({x},{y}) scale({k})"><path d="M-10,0 L52,0 L22,66 L64,66 L-34,196 L-8,96 L-52,96Z" fill="#FFE23D" stroke="{ink}" stroke-width="14" stroke-linejoin="round"/></g>'
    return s


def leaf(x, y, L, W, a, c, ink, v="#fff"):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({a:.0f})"><path d="M0,0 C{W},{-L * .3:.0f} {W * .8:.0f},{-L * .75:.0f} 0,{-L} C{-W * .8:.0f},{-L * .75:.0f} {-W},{-L * .3:.0f} 0,0Z" fill="{c}" stroke="{ink}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M0,-12 L0,{-L * .78:.0f}" stroke="{v}" stroke-width="5" opacity=".35"/></g>')


def lol(u="lo", body=True):
    ink = CH["lol"]["ink"]
    s = ""
    greens = ["#2F7D32", "#3F9A3A", "#57B846", "#2A6B2E"]
    for ring, (R1, R2, n, L) in enumerate(((232, 190, 26, 128), (190, 158, 22, 112))):
        for i in range(n):
            a = 360 / n * i + ring * 8
            x, y = R1 * math.cos(math.radians(a)) * .9, R2 * math.sin(math.radians(a)) * .9 + 26
            s += leaf(x, y, L, 44, a + 90 + (i * 37 % 21 - 10), greens[(i + ring) % 4], ink)
    s += f'<ellipse cx="0" cy="28" rx="206" ry="178" fill="#1E4E23" stroke="{ink}" stroke-width="12"/><ellipse cx="-10" cy="16" rx="176" ry="150" fill="#2E6E31"/>'
    s += eye(-78, 4, 66, 74, (.55, 0), .20, ink, "#E08A12", lidc="#3F9A3A", tilt=9, uid=u + "l") + eye(82, 4, 66, 74, (.45, 0), .20, ink, "#E08A12", lidc="#3F9A3A", tilt=-9, uid=u + "r")
    s += f'<path d="M-84,112 C-34,150 56,146 104,92" stroke="{ink}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M-20,138 L-4,166 L16,140Z" fill="#fff" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
    for x, y in ((-196, 96), (206, 70)):
        s += "".join(f'<circle cx="{x + 25 * math.cos(math.radians(q)):.0f}" cy="{y + 25 * math.sin(math.radians(q)):.0f}" r="19" fill="#FF8AB8" stroke="{ink}" stroke-width="7"/>' for q in range(0, 360, 72)) + f'<circle cx="{x}" cy="{y}" r="15" fill="#FFE23D" stroke="{ink}" stroke-width="6"/>'
    # explorer hat
    s += (f'<g transform="rotate(-7)"><path d="M-186,-122 C-198,-262 -96,-338 4,-338 C104,-338 200,-262 188,-122Z" fill="#F0DDB0" stroke="{ink}" stroke-width="14" stroke-linejoin="round"/><path d="M80,-324 C168,-286 196,-214 188,-122 L104,-122 C134,-200 124,-268 80,-324Z" fill="#A98148" opacity=".6"/>'
          f'<path d="M-190,-166 C-70,-138 70,-138 190,-166 L192,-112 C70,-88 -70,-88 -192,-112Z" fill="#8A4B22" stroke="{ink}" stroke-width="10"/><path d="M-316,-96 C-220,-142 -110,-116 0,-116 C110,-116 220,-142 316,-96 C250,-44 130,-66 0,-66 C-130,-66 -250,-44 -316,-96Z" fill="#E3C98F" stroke="{ink}" stroke-width="14" stroke-linejoin="round"/>'
          f'<circle cx="4" cy="-340" r="17" fill="#8A4B22" stroke="{ink}" stroke-width="9"/><path d="M-130,-190 C-126,-250 -80,-300 -30,-312" stroke="#fff" stroke-width="13" opacity=".7" fill="none" stroke-linecap="round"/></g>')
    if body:     # the diary
        s += (f'<g transform="translate(0,316) rotate(5)"><path d="M-196,-86 H196 V190 H-196Z" fill="#7A2E1D" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/><path d="M-182,-72 H-156 V190 H-182Z" fill="#4E1A0E"/><path d="M-120,-40 H160 V60 H-120Z" fill="#F0DDB0" stroke="{ink}" stroke-width="9"/>'
              f'<text x="20" y="34" text-anchor="middle" font-family="luckiest-guy" font-size="70" fill="{ink}">DIARY</text></g>')
        for sg in (-1, 1):
            s += leaf(sg * 246, 392, 150, 52, sg * -62, "#3F9A3A", ink)
    return s


def cs2(u="cs", body=True):
    ink = CH["cs2"]["ink"]
    s = ""
    if body:
        s += f'<path d="M-420,600 C-400,390 -330,320 -200,270 L200,270 C330,320 400,390 420,600Z" fill="#5C6B3C" stroke="{ink}" stroke-width="13"/>'
        for x, y, r in ((-300, 440, 54), (-190, 360, 40), (250, 400, 60), (330, 520, 44), (120, 480, 40), (-60, 500, 44)):
            s += f'<path d="M{x - r},{y} q{r * .6},{-r * .9} {r * 1.2},{-r * .3} q{r * .9},{r * .4} {r * .3},{r} q{-r * .9},{r * .5} {-r * 1.5},{-r * .7}Z" fill="#37431F"/>'
    s += f'<g transform="rotate(4)"><path d="M0,-330 C10,-420 -70,-430 -60,-520" fill="none" stroke="{ink}" stroke-width="34"/><path d="M0,-330 C10,-420 -70,-430 -60,-520" fill="none" stroke="#5E6676" stroke-width="16"/>'
    b = "M0,-346 C140,-346 216,-250 220,-80 C226,120 170,300 0,300 C-170,300 -226,120 -220,-80 C-216,-250 -140,-346 0,-346Z"
    s += f'<clipPath id="{u}c"><path d="{b}"/></clipPath>{grad(u + "g", [(0, "#FFFFFF"), (.5, "#DDE3EE"), (1, "#A3ADC2")])}<path d="{b}" fill="url(#{u}g)" stroke="{ink}" stroke-width="15"/>'
    s += f'<g clip-path="url(#{u}c)"><path d="M130,-350 C230,-200 220,120 90,310 L260,310 V-350Z" fill="#5B6680" opacity=".45"/><path d="M-230,-128 C-120,-94 120,-94 230,-128" stroke="{ink}" stroke-width="12" fill="none"/><path d="M0,-350 V-108" stroke="{ink}" stroke-width="12"/><path d="M-176,-150 C-180,-240 -130,-306 -60,-322" stroke="#fff" stroke-width="18" opacity=".9" fill="none" stroke-linecap="round"/></g>'
    s += f'<rect x="-31" y="-290" width="62" height="128" rx="31" fill="{ink}"/><rect x="-19" y="-278" width="38" height="104" rx="19" fill="#FF9A2E"/>' + "".join(f'<path d="M-19,{y} H19" stroke="{ink}" stroke-width="6"/>' for y in (-256, -234, -212, -190))
    s += eye(-82, 2, 64, 70, (.2, .05), .30, ink, "#E37B22", lidc="#C3CBDB", tilt=12, uid=u + "l") + eye(84, 2, 64, 70, (.1, .05), .30, ink, "#E37B22", lidc="#C3CBDB", tilt=-12, uid=u + "r")
    s += brow(-164, -84, -22, -46, 8, 30, "#15171C") + brow(22, -46, 168, -84, 8, 30, "#15171C")
    s += f'<path d="M-90,134 C-30,116 40,116 98,140" stroke="{ink}" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M-60,120 L-46,152 M-10,114 L-4,148 M44,118 L42,150" stroke="{ink}" stroke-width="8"/>'
    s += f'<g transform="translate(118,96) rotate(-38)"><rect x="-50" y="-18" width="100" height="36" rx="17" fill="#F1C08E" stroke="{ink}" stroke-width="8"/><rect x="-16" y="-18" width="32" height="36" fill="#FBE2C4"/></g>'
    # headset
    s += (f'<path d="M-236,20 C-270,-330 -150,-392 0,-392 C150,-392 270,-330 236,20" fill="none" stroke="{ink}" stroke-width="50"/><path d="M-236,20 C-270,-330 -150,-392 0,-392 C150,-392 270,-330 236,20" fill="none" stroke="#4A5468" stroke-width="26"/>'
          f'<rect x="-300" y="-56" width="98" height="164" rx="42" fill="#FF9A2E" stroke="{ink}" stroke-width="14"/><rect x="202" y="-56" width="98" height="164" rx="42" fill="#D9701A" stroke="{ink}" stroke-width="14"/>'
          f'<path d="M-254,100 C-244,222 -190,244 -118,234" fill="none" stroke="{ink}" stroke-width="24"/><path d="M-254,100 C-244,222 -190,244 -118,234" fill="none" stroke="#8A94AB" stroke-width="9"/><ellipse cx="-96" cy="230" rx="42" ry="28" fill="#22262F" stroke="{ink}" stroke-width="11"/>')
    if body:     # neckerchief
        s += f'<path d="M-206,238 C-90,300 90,300 206,238 L224,300 C90,372 -90,372 -224,300Z" fill="#E9D3A0" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/><path d="M-60,322 L70,322 L8,470Z" fill="#E9D3A0" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#A8632A"/>' for x, y in ((-150, 292), (-84, 316), (150, 292), (84, 316), (0, 360), (6, 404)))
    return s + "</g>"


def valorant(u="va", body=True):
    ink = CH["valorant"]["ink"]
    pink = "#FF5FA8"
    s = ""
    if body:
        s += f'<path d="M-420,600 C-400,390 -330,300 -200,236 L200,236 C330,300 400,390 420,600Z" fill="#3DD6C6" stroke="{ink}" stroke-width="13"/><path d="M100,240 L200,236 C330,300 400,390 420,600 L200,600Z" fill="#157E78" opacity=".7"/><path d="M-262,150 C-280,280 -140,330 0,330 C140,330 280,280 262,150" fill="#2FB9AB" stroke="{ink}" stroke-width="13"/><path d="M-56,320 V430 M56,320 V430" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
    s += '<g transform="rotate(-5)">'
    s += "".join(f'<rect x="-15" y="-330" width="30" height="84" rx="10" fill="#fff" stroke="{ink}" stroke-width="12" transform="rotate({a})"/>' for a in (0, 90, 270))
    s += f'<clipPath id="{u}c"><circle r="236"/></clipPath><circle r="236" fill="#fff" stroke="{ink}" stroke-width="15"/><g clip-path="url(#{u}c)"><circle r="208" fill="{pink}"/><circle r="146" fill="#fff"/><circle r="92" fill="{pink}"/>' + shade(u, '<circle r="236" fill="{fill}"/>', 0, 0, 236, dark=.4) + "</g>"
    s += eye(-84, 18, 66, 74, (.4, -.1), .16, ink, "#157E78", lidc="#E23F88", tilt=8, uid=u + "l") + eye(84, 18, 66, 74, (.3, -.1), .16, ink, "#157E78", lidc="#E23F88", tilt=-8, uid=u + "r")
    s += f'<path d="M-60,132 C-16,158 40,152 78,116" stroke="{ink}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M70,106 q18,4 22,22" stroke="{ink}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    # headband with tails, a small aim mark on it
    s += (f'<path d="M206,-128 C290,-170 330,-120 390,-150 L372,-92 C320,-70 280,-106 214,-84Z" fill="#157E78" stroke="{ink}" stroke-width="12" stroke-linejoin="round"/><path d="M210,-104 C280,-90 300,-40 360,-40 L322,2 C270,-6 250,-58 206,-72Z" fill="#3DD6C6" stroke="{ink}" stroke-width="12" stroke-linejoin="round"/>'
          f'<path d="M-226,-92 C-110,-138 110,-138 226,-92 L200,-164 C100,-204 -100,-204 -200,-164Z" fill="#3DD6C6" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/>'
          f'<circle cx="0" cy="-156" r="34" fill="{ink}"/><circle cx="0" cy="-156" r="21" fill="none" stroke="#fff" stroke-width="7"/><path d="M0,-196 V-170 M0,-142 V-116 M-40,-156 H-14 M14,-156 H40" stroke="#fff" stroke-width="7"/><circle cx="0" cy="-156" r="6" fill="{pink}"/></g>')
    return s


def sportsgames(u="sg", body=True):
    ink = CH["sportsgames"]["ink"]
    s = ""
    if body:
        s += (f'<path d="M-400,600 C-390,400 -310,320 -170,250 L170,250 C310,320 390,400 400,600Z" fill="#12203F" stroke="{ink}" stroke-width="13"/><path d="M-160,248 C-80,350 80,350 160,248" fill="none" stroke="#3DE8FF" stroke-width="24"/>'
              f'<text x="0" y="520" text-anchor="middle" font-family="pixelify-sans" font-weight="700" font-size="190" fill="#fff" stroke="{ink}" stroke-width="16" paint-order="stroke">99</text>')
    b = "M-190,-170 C-90,-186 90,-186 190,-170 C290,-154 338,-20 350,130 C356,226 290,262 232,206 L150,120 C130,112 -130,112 -150,120 L-232,206 C-290,262 -356,226 -350,130 C-338,-20 -290,-154 -190,-170Z"
    # a wider chin for the mouth between the grips
    chin = "M-176,60 C-176,216 -100,250 0,250 C100,250 176,216 176,60Z"
    s += f'<g transform="rotate(-5)">{grad(u + "g", [(0, "#FFFFFF"), (.55, "#DCE3F2"), (1, "#9FABC8")])}'
    for x in (-180, 180):
        s += f'<path d="M{x - 78},-160 C{x - 74},-216 {x + 74},-216 {x + 78},-160Z" fill="#59617A" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/>'
    s += f'<path d="{chin}" fill="#C3CCE0" stroke="{ink}" stroke-width="15"/><path d="{b}" fill="url(#{u}g)" stroke="{ink}" stroke-width="15" stroke-linejoin="round"/><path d="M-150,120 C-130,112 130,112 150,120 L150,96 H-150Z" fill="#DCE3F2"/><path d="M-286,-80 C-258,-128 -214,-140 -170,-146" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round"/>'
    # d-pad and buttons
    s += f'<path d="M-296,28 h34 v-34 h36 v34 h34 v36 h-34 v34 h-36 v-34 h-34Z" fill="#2B3247" stroke="{ink}" stroke-width="10" stroke-linejoin="round"/>'
    for x, y, c in ((244, 0, "#FFD23F"), (206, 40, "#3DE8FF"), (284, 40, "#FF4A6B"), (246, 80, "#5BE36B")):
        s += f'<circle cx="{x}" cy="{y}" r="21" fill="{c}" stroke="{ink}" stroke-width="9"/>'
    s += f'<path d="M-30,-184 L-10,-140 L-34,-112 L0,-84" stroke="{ink}" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M308,112 L276,140 L300,164 L268,196" stroke="{ink}" stroke-width="11" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
    s += f'<g transform="translate(-272,150) rotate(38)"><rect x="-56" y="-20" width="112" height="40" rx="19" fill="#F1C08E" stroke="{ink}" stroke-width="9"/><rect x="-18" y="-20" width="36" height="40" fill="#FBE2C4"/></g>'
    # the thumbsticks are the eyes
    for x in (-84, 84):
        s += f'<circle cx="{x}" cy="-34" r="94" fill="#2B3247" stroke="{ink}" stroke-width="12"/>'
    s += eye(-84, -34, 72, 72, (.35, .1), .14, ink, "#FF4A2E", lidc="#2B3247", tilt=16, uid=u + "l", pr=.36) + eye(84, -34, 72, 72, (-.35, .1), .14, ink, "#FF4A2E", lidc="#2B3247", tilt=-16, uid=u + "r", pr=.36)
    s += brow(-180, -150, -22, -92, 6, 32, "#1B2030") + brow(22, -92, 180, -150, 6, 32, "#1B2030")
    m = "M-122,112 C-60,96 60,96 122,112 C132,170 108,210 0,210 C-108,210 -132,170 -122,112Z"
    s += f'<clipPath id="{u}m"><path d="{m}"/></clipPath><path d="{m}" fill="#fff" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/><g clip-path="url(#{u}m)"><path d="M-130,156 H130" stroke="{ink}" stroke-width="9"/>' + "".join(f'<path d="M{x},96 V214" stroke="{ink}" stroke-width="7"/>' for x in range(-88, 100, 44)) + "</g>"
    # sweatband of anger lines and steam
    s += f'<g fill="none" stroke="{ink}" stroke-width="30" stroke-linecap="round"><path d="M-250,-250 c-30,-40 30,-60 0,-104"/><path d="M250,-250 c30,-40 -30,-60 0,-104"/></g><g fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"><path d="M-250,-250 c-30,-40 30,-60 0,-104"/><path d="M250,-250 c30,-40 -30,-60 0,-104"/></g>'
    s += f'<g transform="translate(8,-236)"><path d="M-52,-14 C-20,-18 -16,-22 -12,-54 M52,-14 C20,-18 16,-22 12,-54 M-52,16 C-20,20 -16,24 -12,56 M52,16 C20,20 16,24 12,56" stroke="{ink}" stroke-width="28" fill="none" stroke-linecap="round"/><path d="M-52,-14 C-20,-18 -16,-22 -12,-54 M52,-14 C20,-18 16,-22 12,-54 M-52,16 C-20,20 -16,24 -12,56 M52,16 C20,20 16,24 12,56" stroke="#FFD23F" stroke-width="13" fill="none" stroke-linecap="round"/></g>'
    return s + "</g>"


def dota2(u="do", body=True):
    ink = CH["dota2"]["ink"]
    b = "M0,-268 C170,-268 236,-150 236,20 C240,190 262,330 300,470 C250,440 220,450 180,520 C140,450 90,450 50,540 C10,450 -40,450 -80,530 C-120,450 -170,440 -210,510 C-240,440 -270,430 -310,460 C-262,330 -240,190 -236,20 C-236,-150 -170,-268 0,-268Z"
    s = f'<g transform="rotate(4)"><radialGradient id="{u}a" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#7CFFD8" stop-opacity=".55"/><stop offset="1" stop-color="#7CFFD8" stop-opacity="0"/></radialGradient><ellipse cy="0" rx="430" ry="430" fill="url(#{u}a)"/>'
    s += f'<clipPath id="{u}c"><path d="{b}"/></clipPath>{grad(u + "g", [(0, "#F4FFFB"), (.55, "#B9F3DF"), (1, "#5FBFA6")])}<path d="{b}" fill="url(#{u}g)" stroke="{ink}" stroke-width="15" stroke-linejoin="round"/><g clip-path="url(#{u}c)"><path d="M130,-280 C240,-60 170,260 210,560 L340,560 V-280Z" fill="#1F6F60" opacity=".4"/></g>'
    s += eye(-84, 0, 64, 78, (.35, .1), .0, ink, "#1F9A7C", uid=u + "l", pr=.44) + eye(82, 0, 64, 78, (.25, .1), .0, ink, "#1F9A7C", uid=u + "r", pr=.44)
    m = "M-86,112 C-40,126 50,124 98,98 C98,166 50,194 6,194 C-42,194 -78,166 -86,112Z"
    s += f'<clipPath id="{u}m"><path d="{m}"/></clipPath><path d="{m}" fill="#123B33" stroke="{ink}" stroke-width="12" stroke-linejoin="round"/><g clip-path="url(#{u}m)"><path d="M-90,100 L104,84 V126 L-90,140Z" fill="#fff"/><ellipse cx="10" cy="196" rx="52" ry="28" fill="#5FE0BE"/></g>'
    # battered horned helmet
    for sg in (-1, 1):
        s += f'<path d="M{sg * 196},-170 C{sg * 300},-170 {sg * 350},-250 {sg * 330},-372 C{sg * 292},-300 {sg * 244},-276 {sg * 176},-262Z" fill="#F0E2C0" stroke="{ink}" stroke-width="14" stroke-linejoin="round"/><path d="M{sg * 236},-190 l{sg * 14},-68 M{sg * 280},-222 l{sg * 6},-58" stroke="#A98148" stroke-width="10"/>'
    s += (f'<path d="M-232,-108 C-240,-270 -130,-360 0,-360 C130,-360 240,-270 232,-108 C130,-150 -130,-150 -232,-108Z" fill="#8791A6" stroke="{ink}" stroke-width="15" stroke-linejoin="round"/><path d="M90,-344 C200,-292 240,-210 232,-108 C200,-122 170,-130 140,-134 C168,-216 146,-286 90,-344Z" fill="#3D4560" opacity=".7"/>'
          f'<path d="M-246,-88 C-120,-150 120,-150 246,-88 L240,-150 C120,-206 -120,-206 -240,-150Z" fill="#E0A52A" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/><path d="M-26,-262 H26 L34,-24 L0,28 L-34,-24Z" fill="#E0A52A" stroke="{ink}" stroke-width="13" stroke-linejoin="round" transform="translate(0,-60)"/>'
          f'<path d="M-120,-318 L-96,-276 L-124,-250 L-104,-206" stroke="{ink}" stroke-width="11" fill="none" stroke-linejoin="round" stroke-linecap="round"/>' + "".join(f'<circle cx="{x}" cy="{-122 - (1 - (x / 210) ** 2) * 50:.0f}" r="11" fill="#FFE08A" stroke="{ink}" stroke-width="6"/>' for x in (-196, -120, 120, 196)))
    # the coin it pays with
    s += (f'<g transform="translate(208,232) rotate(12)"><circle r="104" fill="#D8930A" stroke="{ink}" stroke-width="15"/><circle r="80" fill="#FFC83D"/><path d="M-46,34 L-56,-28 L-24,-4 L0,-44 L24,-4 L56,-28 L46,34Z" fill="#B87900" stroke="#8A5600" stroke-width="7" stroke-linejoin="round"/><path d="M-62,-38 C-46,-66 -22,-78 4,-78" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/></g>'
          f'<path d="M96,250 C116,214 150,216 158,246 C166,280 130,300 104,290Z" fill="#D9FFF2" stroke="{ink}" stroke-width="12"/>')
    return s + "</g>"


HOST = dict(celebrity=celebrity, politics=politics, business=business, chess=chess, fortnite=fortnite, lol=lol, cs2=cs2,
            valorant=valorant, sportsgames=sportsgames, dota2=dota2)


def avatar(k):
    c = CH[k]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="800" viewBox="0 0 800 800"><defs><radialGradient id="bg" cx=".5" cy=".42" r=".72"><stop offset="0" stop-color="{c["bg"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></radialGradient></defs>'
            f'<rect width="800" height="800" fill="url(#bg)"/>' + rays(400, 400, 760, 14, "#fff", .07) +
            f'<circle cx="400" cy="420" r="338" fill="{c["hi"]}" opacity=".18"/><g transform="translate(400,{c["dy"]}) scale({c["sc"]})">{HOST[k]("a" + k[:2])}</g></svg>')


def host(k):
    """The host alone on a clear 640x640 picture: the small figure of the videos and thumbnails."""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="640" viewBox="0 0 640 640"><g transform="translate(320,352) scale(.76)">{HOST[k]("h" + k[:2])}</g></svg>'


# ------------------------------------------------------------------ banner worlds (2560x1440, strip y 508-932, safe x 507-2053)
def _sky(c0, c1, mid=None):
    return ('<linearGradient id="sky" x2="0" y2="1">' + f'<stop stop-color="{c0}"/>' + (f'<stop offset=".5" stop-color="{mid}"/>' if mid else "") +
            f'<stop offset="1" stop-color="{c1}"/></linearGradient><rect width="2560" height="1440" fill="url(#sky)"/>')


def _towers(seed, y, lo, hi, c, win, step=120, w=104):
    s, i = "", seed
    for x in range(-40, 2600, step):
        i = (i * 1103515245 + 12345) % 2147483648
        h = lo + i // 9 % (hi - lo)
        s += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}"/>'
        for r in range(int(h // 44)):
            for q in range(3):
                i = (i * 1103515245 + 12345) % 2147483648
                if i // 11 % 3:
                    s += f'<rect x="{x + 14 + q * 29}" y="{y - h + 16 + r * 44}" width="17" height="24" fill="{win}" opacity="{.25 + i // 13 % 6 / 10}"/>'
    return s


def _bill(x, y, a, k=1):
    return (f'<g transform="translate({x},{y}) rotate({a}) scale({k})"><path d="M-84,-40 C-30,-58 30,-22 84,-40 L84,40 C30,58 -30,22 -84,40Z" fill="#7FD98A" stroke="#07201E" stroke-width="9" stroke-linejoin="round"/>'
            f'<circle r="21" fill="#D9F7D6" stroke="#2F7D3A" stroke-width="6"/></g>')


def _tree(x, y, k, c, d):
    return (f'<g transform="translate({x},{y}) scale({k})"><rect x="-13" y="-60" width="26" height="70" fill="{d}"/><path d="M0,-300 L92,-150 H48 L118,-46 H-118 L-48,-150 H-92Z" fill="{c}" stroke="{d}" stroke-width="9" stroke-linejoin="round"/></g>')


def _piece(kind, x, y, k, c, line):
    d = {"pawn": "M-74,0 H74 L60,-34 C34,-50 26,-110 24,-150 H46 V-176 H26 A56,56 0 1 0 -26,-176 H-46 V-150 H-24 C-26,-110 -34,-50 -60,-34Z",
         "king": "M-92,0 H92 L76,-40 C44,-64 34,-150 34,-214 H64 V-246 H44 L74,-352 H20 V-390 H52 V-420 H20 V-456 H-20 V-420 H-52 V-390 H-20 V-352 H-74 L-44,-246 H-64 V-214 H-34 C-34,-150 -44,-64 -76,-40Z",
         "knight": "M-86,0 H86 L70,-38 C40,-120 92,-190 60,-286 C44,-330 10,-344 -6,-372 L-24,-330 C-70,-306 -96,-250 -124,-206 L-96,-170 L-50,-190 C-30,-196 -20,-186 -30,-166 C-60,-120 -76,-90 -70,-38Z"}[kind]
    return f'<path d="{d}" fill="{c}" stroke="{line}" stroke-width="{12 / k:.1f}" stroke-linejoin="round" transform="translate({x},{y}) scale({k})"/>'


def _floor(y, c0, c1, line=None, n=22, spread=520, w0=170):
    s = f'<rect y="{y}" width="2560" height="{1440 - y}" fill="{c0}"/>'
    return s + "".join(f'<path d="M{1280 + i * w0},{y} L{1280 + (i + 1) * w0},{y} L{1280 + (i + 1) * spread},1440 L{1280 + i * spread},1440Z" fill="{c1}"/>' for i in range(-n // 2, n // 2, 2)) + \
        (f'<rect y="{y - 8}" width="2560" height="16" fill="{line}"/>' if line else "")


def world(k):
    if k == "celebrity":
        s = _sky("#1A0212", "#C2186B", "#5E0A3A") + _towers(5, 800, 90, 330, "#2C0620", "#FFD25A")
        s += "".join(f'<path d="M{x},820 L{x + a - 90},-60 L{x + a + 90},-60Z" fill="#FFF1C9" opacity=".16"/>' for x, a in ((260, 420), (420, -260), (2120, 260), (2330, -520), (1300, 60)))
        s += "".join(f'<path d="{STAR(x, y, r, r * .45)}" fill="#FFD25A" opacity=".9"/>' for x, y, r in ((160, 560, 40), (2180, 480, 54), (2440, 650, 34), (2300, 760, 26), (90, 720, 22)))
        s += '<rect y="800" width="2560" height="640" fill="#2A0719"/><path d="M1080,800 H1480 L2360,1440 H200Z" fill="#D31B3F"/><path d="M1080,800 H1104 L300,1440 H200Z M1456,800 H1480 L2360,1440 H2260Z" fill="#FFD25A"/>'
        for x, y, q in ((2120, 940, 1), (2400, 1000, 1.25)):
            s += f'<g transform="translate({x},{y}) scale({q})"><rect x="-13" y="-220" width="26" height="230" fill="#E9A92B" stroke="#1C0614" stroke-width="9"/><circle cy="-236" r="30" fill="#FFD25A" stroke="#1C0614" stroke-width="9"/><ellipse cy="12" rx="56" ry="16" fill="#E9A92B" stroke="#1C0614" stroke-width="9"/></g>'
        s += '<path d="M2120,734 C2190,890 2320,890 2400,740" fill="none" stroke="#1C0614" stroke-width="40"/><path d="M2120,734 C2190,890 2320,890 2400,740" fill="none" stroke="#B0123A" stroke-width="23"/>'
        return s + lights([330, 2240], 300, "#FFF3D0")
    if k == "politics":
        s = _sky("#050B1C", "#29509C")
        g = "".join(f'<ellipse rx="{r}" ry="430"/>' for r in (90, 220, 330, 400)) + "".join(f'<path d="M{-math.sqrt(430 ** 2 - y * y):.0f},{y} H{math.sqrt(430 ** 2 - y * y):.0f}"/>' for y in (-340, -190, 0, 190, 340))
        s += f'<g transform="translate(2230,690) rotate(-16)"><circle r="430" fill="#163466"/><path d="M-330,-150 C-260,-270 -120,-300 -60,-210 C-20,-150 -110,-110 -90,-40 C-70,40 -190,60 -230,-10 C-250,-60 -350,-60 -330,-150Z M-110,90 C-50,60 30,90 20,170 C10,250 -60,330 -100,290 C-140,240 -160,130 -110,90Z M80,-280 C180,-320 330,-230 350,-90 C300,-30 220,-90 190,-20 C150,40 60,-20 90,-90 C110,-150 40,-220 80,-280Z M190,80 C260,50 340,90 310,170 C270,240 180,220 170,160Z" fill="#3F74C9"/><g fill="none" stroke="#9CC4FF" stroke-width="6" opacity=".45">{g}<path d="M0,-430 V430"/></g><circle r="430" fill="none" stroke="#9CC4FF" stroke-width="12"/></g>'
        for i, c in enumerate(("#E2261F", "#F6F1E4", "#2F63C4", "#FFD23A", "#2E9E5B", "#F6F1E4", "#E2261F")):
            x = 30 + i * 92
            s += f'<path d="M{x},1000 V330" stroke="#0A1226" stroke-width="16"/><circle cx="{x}" cy="322" r="17" fill="#FFD23A"/><path d="M{x + 7},352 C{x + 46},330 {x + 50},404 {x + 84},372 L{x + 84},620 C{x + 50},650 {x + 46},580 {x + 7},610Z" fill="{c}"/>'
        s += '<path d="M0,952 C640,900 1920,900 2560,952 V1440 H0Z" fill="#6E4425"/><path d="M0,952 C640,900 1920,900 2560,952 V984 C1920,932 640,932 0,984Z" fill="#9A6236"/>'
        for x in (1650, 2060, 2440):
            s += f'<path d="M{x},960 C{x},880 {x - 30},850 {x - 60},830" fill="none" stroke="#0A1226" stroke-width="15"/><ellipse cx="{x - 70}" cy="822" rx="32" ry="19" fill="#23262F" stroke="#0A1226" stroke-width="7" transform="rotate(34 {x - 70} 822)"/>'
        return s + lights([300, 1200], 120, "#DCE8FF")
    if k == "business":
        s = _sky("#03201E", "#14A895") + _towers(21, 820, 150, 520, "#0A4A44", "#FFE58A", 150, 132) + '<rect y="816" width="2560" height="630" fill="#063A36"/>'
        s += "".join(f'<path d="M{x},500 V1100" stroke="#0E8C7F" stroke-width="4" opacity=".5"/>' for x in range(1900, 2561, 90))
        p = "M1880,560 L1990,500 L2070,610 L2150,540 L2250,760 L2320,700 L2470,960"
        s += f'<path d="{p}" fill="none" stroke="#07201E" stroke-width="52" stroke-linejoin="round" stroke-linecap="round"/><path d="{p}" fill="none" stroke="#FF4B4B" stroke-width="28" stroke-linejoin="round" stroke-linecap="round"/><path d="M2520,1046 L2396,980 L2516,888Z" fill="#FF4B4B" stroke="#07201E" stroke-width="14" stroke-linejoin="round"/>'
        s += "".join(_bill(*b) for b in ((150, 560, -18, 1.1), (330, 720, 24, .9), (110, 880, 12, 1.2), (400, 480, -34, .8), (2080, 880, -20, 1), (2440, 560, 26, 1.1), (1960, 420, 14, .8)))
        return s + lights([200, 1300], 110, "#FFF3B0")
    if k == "chess":
        s = _sky("#1B0B04", "#B4632B") + "".join(f'<path d="M{x},150 h210 v520 h-210Z" fill="#FFD98A" opacity=".18"/><path d="M{x + 105},150 v520 M{x},410 h210" stroke="#1B0B04" stroke-width="12" opacity=".5"/>' for x in (120, 700, 1280, 1860, 2320))
        s += '<rect y="820" width="2560" height="640" fill="#E8CFA0"/>'
        ys = [820, 868, 930, 1012, 1124, 1280, 1480]
        for r in range(6):
            f0, f1 = (ys[r] - 700) / 120, (ys[r + 1] - 700) / 120
            for i in range(-22, 22):
                if (i + r) % 2:
                    s += f'<path d="M{1280 + i * 118 * f0:.0f},{ys[r]} L{1280 + (i + 1) * 118 * f0:.0f},{ys[r]} L{1280 + (i + 1) * 118 * f1:.0f},{ys[r + 1]} L{1280 + i * 118 * f1:.0f},{ys[r + 1]}Z" fill="#6B3315"/>'
        s += _piece("king", 2310, 1010, 1.25, "#2A1408", "#0F0602") + _piece("pawn", 2080, 960, 1.0, "#F7E6C4", "#160A05") + _piece("knight", 2500, 940, 1.0, "#F7E6C4", "#160A05") + _piece("pawn", 200, 980, 1.2, "#2A1408", "#0F0602") + _piece("knight", 400, 930, .9, "#2A1408", "#0F0602")
        return s + lights([300, 2200], 90, "#FFE0A0")
    if k == "fortnite":
        s = _sky("#4C1AA8", "#7FD6FF", "#2F8FE8")
        s += '<path d="M-100,1100 C200,300 900,60 1400,60 C1900,60 2500,300 2700,1100Z" fill="#8B45E8" opacity=".30"/><path d="M-100,1100 C200,300 900,60 1400,60 C1900,60 2500,300 2700,1100" fill="none" stroke="#D9B3FF" stroke-width="18" opacity=".8"/>'
        s += "".join(f'<path d="M{x},{y} l46,0 l-20,70 l40,0 l-92,150 l22,-104 l-42,0Z" fill="#FFE23D" stroke="#150A2B" stroke-width="11" stroke-linejoin="round"/>' for x, y in ((2230, 330), (420, 380), (2440, 470)))
        s += '<path d="M0,850 C300,740 520,820 820,800 C1300,770 1700,860 2560,760 V1440 H0Z" fill="#4DBB3F"/><path d="M0,960 C500,880 1200,980 2560,880 V1440 H0Z" fill="#2F9A33"/>'
        s += "".join(_tree(*t) for t in ((90, 880, .95, "#1E7A3A", "#0E3B22"), (250, 910, .75, "#26904A", "#0E3B22"), (1990, 850, .7, "#1E7A3A", "#0E3B22"), (2470, 860, .95, "#26904A", "#0E3B22")))
        s += '<g stroke="#4A2A12" stroke-width="12" stroke-linejoin="round"><path d="M2120,860 V640 H2330 V860Z" fill="#C58A4C"/><path d="M2120,640 V470 H2225 V640Z" fill="#D9A366"/><path d="M2330,640 L2225,470 H2330Z" fill="#B57A3E"/><path d="M2120,750 H2330 M2225,640 V860 M2120,640 L2225,750 M2225,750 L2330,640" fill="none"/></g>'
        return s
    if k == "lol":
        s = _sky("#0A2B22", "#E8B94A", "#3C8A4A")
        s += "".join(f'<path d="M{x},1440 C{x + 30},900 {x - 30},500 {x + d},-20 L{x + d + w},-20 C{x + w - 20},500 {x + w + 40},900 {x + w + 60},1440Z" fill="{c}"/>' for x, d, w, c in ((40, 60, 130, "#17382A"), (330, -40, 90, "#1F4A34"), (2030, 50, 90, "#1F4A34"), (2330, -50, 150, "#17382A")))
        s += '<path d="M0,860 C500,800 900,900 1300,850 C1800,800 2200,880 2560,820 V1440 H0Z" fill="#2F7D32"/><path d="M1500,860 C1700,960 1500,1100 1900,1440 H2500 C2100,1100 2200,960 1760,850Z" fill="#4FC3E8"/><path d="M1620,900 q80,40 150,0 M1760,1000 q90,36 170,0" stroke="#fff" stroke-width="10" fill="none" opacity=".8"/>'
        for x, y in ((1960, 850), (2250, 910), (250, 960), (480, 850)):
            s += f'<path d="M{x - 46},{y} L{x - 36},{y - 250} L{x + 30},{y - 270} L{x + 44},{y}Z" fill="#9AA38F" stroke="#142008" stroke-width="12" stroke-linejoin="round"/><path d="M{x - 60},{y - 250} h110 l-10,-46 h-92Z" fill="#B9C2AB" stroke="#142008" stroke-width="12" stroke-linejoin="round"/><path d="M{x - 10},{y - 190} l22,30 l-22,30 l-22,-30Z" fill="#6BE6FF"/>'
        for i in range(46):
            x = (i * 977) % 2600 - 20
            s += leaf(x, 1010 + (i * 53) % 70, 120 + i * 29 % 60, 40, (i * 47) % 70 - 35, ("#3F9A3A", "#57B846", "#2F7D32")[i % 3], "#142008")
        s += "".join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="17" fill="#FFE23D"/><ellipse cx="{x + 44}" cy="{y}" rx="13" ry="17" fill="#FFE23D"/>' for x, y in ((2120, 700), (130, 640), (2440, 610)))
        return s
    if k == "cs2":
        s = _sky("#2F6FA8", "#FFD79A", "#E9A65B") + '<circle cx="2200" cy="330" r="110" fill="#FFF3C9"/>'
        s += '<path d="M0,860 V470 H190 V380 H420 V520 H560 V860Z" fill="#C98B4E"/><path d="M1840,860 V500 H2010 V390 H2290 V470 H2560 V860Z" fill="#D49A5C"/><path d="M560,860 V600 H820 V560 H1100 V640 H1500 V590 H1840 V860Z" fill="#B87A40"/>'
        for x, y, w, h in ((80, 860, 120, 210), (2100, 860, 150, 250), (900, 860, 110, 150), (1600, 860, 110, 160)):
            s += f'<path d="M{x},{y} V{y - h + w / 2} A{w / 2},{w / 2} 0 0 1 {x + w},{y - h + w / 2} V{y}Z" fill="#4A2A12"/>'
        s += "".join(f'<rect x="{x}" y="{y}" width="46" height="60" rx="6" fill="#5A3416"/>' for x, y in ((250, 440), (340, 440), (470, 600), (1900, 560), (2070, 450), (2180, 450), (2400, 540), (2470, 540)))
        s += _floor(856, "#E3B071", "#D9A25F")
        for x, y, q in ((2330, 990, 1.2), (2490, 960, .9), (2380, 850, .9), (120, 1010, 1.2), (300, 960, .85)):
            s += f'<g transform="translate({x},{y}) scale({q})" stroke="#17110C" stroke-width="10" stroke-linejoin="round"><rect x="-80" y="-140" width="160" height="150" fill="#8A6A3A"/><path d="M-80,-140 L80,10 M80,-140 L-80,10" stroke="#5E4522" stroke-width="14"/><rect x="-80" y="-140" width="160" height="150" fill="none"/></g>'
        return s
    if k == "valorant":
        s = _sky("#0A0B1E", "#7A2F8F", "#2B2F6A") + '<circle cx="2140" cy="420" r="190" fill="#FF5FA8"/><g fill="#2B2F6A">' + "".join(f'<rect x="1900" y="{y}" width="480" height="{h}"/>' for y, h in ((470, 10), (510, 15), (556, 20))) + "</g>"
        s += _towers(33, 830, 160, 470, "#12142E", "#3DE8E0", 128, 110) + _towers(77, 900, 40, 210, "#080A18", "#FF5FA8", 170, 150)
        s += '<rect y="890" width="2560" height="560" fill="#0B0D1F"/>' + "".join(f'<path d="M{1280 + i * 90},890 L{1280 + i * 420},1440" stroke="#FF5FA8" stroke-width="5" opacity=".6"/>' for i in range(-15, 16)) + "".join(f'<path d="M0,{y} H2560" stroke="#FF5FA8" stroke-width="5" opacity=".6"/>' for y in (900, 930, 975, 1040, 1130, 1260))
        for x, y, r in ((2200, 760, 92), (2440, 650, 60), (330, 640, 70), (130, 780, 50)):
            s += f'<g transform="translate({x},{y})"><circle r="{r}" fill="#fff" stroke="#0A0B16" stroke-width="11"/><circle r="{r * .72:.0f}" fill="#FF5FA8"/><circle r="{r * .42:.0f}" fill="#fff"/><circle r="{r * .18:.0f}" fill="#FF5FA8"/></g>'
        return s
    if k == "sportsgames":
        s = _sky("#230406", "#FF6A3C", "#A81D16") + crowd(300, 790, ["#5E0F10", "#7E1916", "#3E090B", "#3DE8FF", "#FFD23F", "#4A0C0E"], 17)
        s += '<rect y="800" width="854" height="640" fill="#1E9A4E"/><rect x="854" y="800" width="852" height="640" fill="#D98B43"/><rect x="1706" y="800" width="854" height="640" fill="#3A3F4C"/>'
        s += '<g fill="none" stroke="#fff" stroke-width="12"><path d="M0,900 H520 V1200"/><ellipse cx="60" cy="1080" rx="210" ry="70"/></g>' + "".join(f'<path d="M{x},800 h60 l60,60 h-60Z" fill="{"#fff" if i % 2 else "#E3262F"}" transform="translate(0,0)"/>' for i, x in enumerate(range(1706, 2560, 60)))
        s += '<path d="M2060,1440 L2170,870 H2200 L2300,1440Z" fill="#fff" opacity=".85"/>'
        s += '<g transform="translate(2330,900)" stroke="#190508" stroke-width="13" stroke-linejoin="round"><path d="M-220,0 C-200,-60 -120,-80 -60,-84 L-10,-130 H60 L90,-84 C170,-80 230,-50 236,0Z" fill="#3DE8FF"/><circle cx="-130" cy="4" r="54" fill="#1B2030"/><circle cx="140" cy="4" r="54" fill="#1B2030"/><path d="M190,-60 V-150 H270 V-120" fill="#FFD23F"/><circle cx="24" cy="-120" r="34" fill="#FFD23F"/></g>'
        s += "".join(f'<rect x="{x}" y="{y}" width="{q}" height="{q}" fill="{c}"/>' for x, y, q, c in ((180, 420, 46, "#3DE8FF"), (240, 370, 30, "#fff"), (90, 540, 34, "#FFD23F"), (2100, 420, 46, "#FFD23F"), (2180, 500, 30, "#3DE8FF"), (2460, 380, 38, "#fff"), (380, 600, 28, "#fff"), (430, 470, 40, "#FFD23F")))
        s += '<g transform="translate(250,800)"><circle cy="-60" r="62" fill="#fff" stroke="#190508" stroke-width="12"/><path d="M-20,-92 h40 l14,36 l-34,26 l-34,-26Z" fill="#190508"/></g>'
        return s + lights([420, 1700], 140, "#FFE3C9")
    s = _sky("#08020A", "#8E2230", "#3A0D1C") + '<circle cx="2160" cy="400" r="170" fill="#FFE9B8"/><circle cx="2110" cy="360" r="26" fill="#E3C98A"/><circle cx="2220" cy="450" r="36" fill="#E3C98A"/>'
    s += '<path d="M0,760 L200,560 L380,720 L560,540 L820,760 L1200,620 L1500,770 L1800,600 L2100,760 L2300,640 L2560,780 V900 H0Z" fill="#1E0711"/>'
    s += '<rect y="850" width="2560" height="600" fill="#2C3A22"/><path d="M1300,850 C1500,960 1900,980 1700,1440 H2400 C2500,1100 2100,960 1560,850Z" fill="#4AA8C0"/>'
    for x, c, d in ((250, "#7CFFB0", "#23543A"), (2360, "#FF6A4A", "#5E1C16")):
        s += f'<g transform="translate({x},940)" stroke="#120509" stroke-width="13" stroke-linejoin="round"><path d="M-90,0 L-64,-330 H64 L90,0Z" fill="{d}"/><path d="M-100,-330 H100 L84,-420 H54 V-380 H20 V-420 H-20 V-380 H-54 V-420 H-84Z" fill="{d}"/><path d="M0,-290 l40,60 l-40,66 l-40,-66Z" fill="{c}"/></g><circle cx="{x}" cy="710" r="150" fill="{c}" opacity=".16"/>'
    for x, y, a in ((2090, 1000, -8), (480, 1010, 10), (2540, 1040, -12)):
        s += f'<g transform="translate({x},{y}) rotate({a})"><path d="M-62,0 V-120 C-62,-190 62,-190 62,-120 V0Z" fill="#8791A6" stroke="#120509" stroke-width="12"/><path d="M0,-150 V-60 M-28,-120 H28" stroke="#3D4560" stroke-width="13"/></g>'
    s += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFC83D" stroke="#120509" stroke-width="8"/>' for x, y, r in ((2180, 1010, 24), (2220, 1024, 24), (2200, 984, 24), (400, 1030, 22), (90, 1040, 26)))
    return s + "".join(f'<ellipse cx="{x}" cy="{y}" rx="420" ry="46" fill="#9BE8D2" opacity=".18"/>' for x, y in ((400, 900), (1300, 880), (2200, 910)))


def banner(k):
    c = CH[k]
    x, f = 1010, c["fs"][0]
    y2 = 806
    y1 = y2 - f * c.get("lead", .90)
    st = f'font-family="{c["font"]}" paint-order="stroke" stroke="{c["ink"]}" stroke-width="28" stroke-linejoin="round" font-size="{f}"'
    l1, l2 = c["name"]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 2560 1440">{world(k)}'
            f'<linearGradient id="dk" x2="1" y2="0"><stop stop-color="{c["bg2"]}" stop-opacity=".12"/><stop offset=".26" stop-color="{c["bg2"]}" stop-opacity=".86"/><stop offset=".64" stop-color="{c["bg2"]}" stop-opacity=".80"/><stop offset=".80" stop-color="{c["bg2"]}" stop-opacity=".05"/></linearGradient>'
            f'<rect width="2560" height="1440" fill="url(#dk)"/>'
            f'<g transform="translate(748,{c.get("hy", 752)}) scale({c.get("hs", .60)})"><circle r="350" cy="-40" fill="{c["hi"]}" opacity=".18"/>{HOST[k]("n" + k[:2])}</g>'
            f'<rect y="1076" width="2560" height="364" fill="{c["bg2"]}"/><rect y="1076" width="2560" height="30" fill="{c["hi"]}"/><rect y="1106" width="2560" height="12" fill="{c["ink"]}"/>'
            f'<g {st} fill="{c["ink"]}" transform="translate(8,10)"><text x="{x}" y="{y1:.0f}">{l1}</text><text x="{x}" y="{y2:.0f}">{l2}</text></g>'
            f'<g {st}><text id="t1" x="{x}" y="{y1:.0f}" fill="{c["txt"]}">{l1}</text><text id="t2" x="{x}" y="{y2:.0f}" fill="{c["hi"]}">{l2}</text></g>'
            f'<g id="tg"><text x="{x + 4}" y="{y2 + 88:.0f}" font-family="barlow-condensed" font-weight="700" font-size="56" fill="#fff" paint-order="stroke" stroke="{c["ink"]}" stroke-width="12" stroke-linejoin="round">{c["tag"]}</text></g></svg>')


def main(out, ids):
    from playwright.sync_api import sync_playwright
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:                       # the image of the cloud sessions keeps its browser here
            b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        for k in ids or CH:
            for kind, svg, w, h in (("profile", avatar(k), 800, 800), ("cover", banner(k), 2560, 1440), ("host", host(k), 640, 640)):
                pg = b.new_page(viewport={"width": w, "height": h})
                pg.set_content(A.page(svg))
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(150)
                if kind == "cover":   # everything important must sit inside the mobile safe area (507..2053 x 508..932)
                    for i in ("t1", "t2", "tg"):
                        q = pg.evaluate(f"(()=>{{const r=document.getElementById('{i}').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom].map(Math.round)}})()")
                        print(k, i, q, "" if q[0] >= 507 and q[2] <= 2053 and q[3] <= 940 else "OUTSIDE SAFE AREA")
                pg.screenshot(path=str(out / f"{k}-{kind}.png"), omit_background=kind == "host")
                pg.close()
        b.close()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
