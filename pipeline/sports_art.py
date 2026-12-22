"""Hosts and channel art for the five US sports channels. Original characters drawn as SVG.

    python pipeline/sports_art.py <outdir>      # avatar (800x800) and banner (2560x1440) PNG for every channel

Each host is the sport's ball (or puck) with its own hat, face and prop. No team logo, league mark or real player.
Fonts are open licence (OFL), in assets/sports/fonts.
"""
import base64
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "sports" / "fonts"

CH = {
    "football": dict(name=["Fourth", "and Strange"], tag="Football stories too strange to make up", font="alfa-slab-one", ls=0,
                     bg="#0E4A36", bg2="#062419", hi="#FFC42E", txt="#FFF4DC", ink="#120C08", fs=[124, 124]),
    "basketball": dict(name=["Airball", "Archives"], tag="The basketball stories nobody told you", font="bungee", ls=0,
                       bg="#4B2BB5", bg2="#160A44", hi="#FF8A1F", txt="#FFF3E2", ink="#120A24", fs=[128, 128]),
    "baseball": dict(name=["Ninth Inning", "Files"], tag="Old ballpark secrets, reopened", font="oleo-script-swash-caps", ls=0,
                     bg="#C2282D", bg2="#560B12", hi="#FFD977", txt="#FFF6E6", ink="#1A0B10", fs=[150, 150]),
    "soccer": dict(name=["Stoppage", "Time Tales"], tag="Soccer’s wildest true stories", font="archivo-black", ls=-3,
                   bg="#1463F3", bg2="#06205E", hi="#FFE03A", txt="#FFFFFF", ink="#081028", fs=[126, 126]),
    "hockey": dict(name=["Thin Ice", "Stories"], tag="Hockey’s coldest true stories", font="passion-one", ls=2,
                   bg="#8FE0F2", bg2="#1E8FB4", hi="#E3262F", txt="#FFFFFF", ink="#0A1A28", fs=[176, 176]),
}


def P(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"


def eye(x, y, rx, ry, look=(0, 0), lid=0.0, ink="#14100E", iris="#5B3216", low=0.0, lidc="#000", tilt=0.0, uid="e", pr=.5):
    """Big cartoon eye. lid/low 0..1: how much the upper/lower lid covers. tilt: lid slant (deg)."""
    px, py = x + look[0] * rx * .42, y + look[1] * ry * .38
    r = min(rx, ry) * pr * 1.25
    s = f'<clipPath id="{uid}"><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/></clipPath>'
    s += f'<ellipse cx="{x}" cy="{y}" rx="{rx + 9}" ry="{ry + 9}" fill="{ink}"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#FFFDF7"/>'
    s += f'<g clip-path="url(#{uid})"><ellipse cx="{x}" cy="{y - ry * .9}" rx="{rx * 1.2}" ry="{ry * .6}" fill="#C9D3E4" opacity=".55"/>'
    s += f'<circle cx="{px}" cy="{py}" r="{r}" fill="{iris}"/><circle cx="{px}" cy="{py + r * .25}" r="{r * .72}" fill="#fff" opacity=".18"/>'
    s += f'<circle cx="{px}" cy="{py}" r="{r * .62}" fill="#0B0808"/>'
    s += f'<circle cx="{px - r * .34}" cy="{py - r * .4}" r="{r * .3}" fill="#fff"/><circle cx="{px + r * .36}" cy="{py + r * .34}" r="{r * .14}" fill="#fff" opacity=".8"/>'
    if lid:
        h = ry * 2 * lid
        s += (f'<g transform="rotate({tilt} {x} {y})"><rect x="{x - rx * 1.6}" y="{y - ry * 1.9}" width="{rx * 3.2}" height="{ry * .9 + h}" fill="{lidc}"/>'
              f'<rect x="{x - rx * 1.6}" y="{y - ry + h - 7}" width="{rx * 3.2}" height="9" fill="{ink}"/></g>')
    if low:
        h = ry * 2 * low
        s += (f'<rect x="{x - rx * 1.5}" y="{y + ry - h}" width="{rx * 3}" height="{ry}" fill="{lidc}"/>'
              f'<rect x="{x - rx * 1.5}" y="{y + ry - h - 2}" width="{rx * 3}" height="8" fill="{ink}"/>')
    return s + "</g>"


def brow(x0, y0, x1, y1, bend, w, c):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - bend
    return (f'<path d="M{x0},{y0} Q{mx},{my - w * .35} {x1},{y1} Q{mx},{my + w * .75} {x0},{y0}Z" fill="{c}" stroke="{c}" stroke-width="{w * .38}" stroke-linejoin="round"/>')


def shade(uid, shape, cx, cy, r, rim="#fff", dark=.55):
    """Ball lighting: soft highlight upper left, core shadow lower right, a thin rim light."""
    return (f'<radialGradient id="{uid}h" gradientUnits="userSpaceOnUse" cx="{cx - r * .42}" cy="{cy - r * .5}" r="{r * 1.75}">'
            f'<stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset=".28" stop-color="#fff" stop-opacity=".08"/>'
            f'<stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{dark}"/></radialGradient>'
            + shape.format(fill=f"url(#{uid}h)"))


def coat(c1, c2, ink, collar, tie=None, y=170):
    """Shoulders and turned-up collar behind and below the head (local units, head centre at 0,0)."""
    s = (f'<path d="M-420,560 C-410,360 -330,270 -190,{y + 60} L190,{y + 60} C330,270 410,360 420,560Z" fill="{c1}" stroke="{ink}" stroke-width="12"/>'
         f'<path d="M60,{y + 70} L190,{y + 60} C330,270 410,360 420,560 L120,560Z" fill="{c2}" opacity=".75"/>')
    if tie:
        s += (f'<path d="M-60,{y + 60} L0,560 L60,{y + 60}Z" fill="#FBF4E6"/><path d="M-20,{y + 72} L20,{y + 72} L32,560 L-32,560Z" fill="{tie}"/>'
              f'<path d="M-28,{y + 50} L28,{y + 50} L18,{y + 96} L-18,{y + 96}Z" fill="{tie}" stroke="{ink}" stroke-width="7"/>')
    s += (f'<path d="M-245,{y - 10} C-250,{y + 70} -190,{y + 150} -40,{y + 235} L-20,{y + 130} C-110,{y + 100} -160,{y + 50} -170,{y}Z" fill="{collar}" stroke="{ink}" stroke-width="11" stroke-linejoin="round"/>'
          f'<path d="M245,{y - 10} C250,{y + 70} 190,{y + 150} 40,{y + 235} L20,{y + 130} C110,{y + 100} 160,{y + 50} 170,{y}Z" fill="{collar}" stroke="{ink}" stroke-width="11" stroke-linejoin="round"/>')
    return s


# ------------------------------------------------------------------ hosts (about 560 units wide, head centre 0,0)
def football(u="fb", body=True):
    ink = CH["football"]["ink"]
    ball = "M-292,8 C-205,-128 -110,-178 0,-178 C110,-178 205,-128 292,8 C205,150 110,196 0,196 C-110,196 -205,150 -292,8Z"
    s = coat("#C79A5B", "#6E4A22", ink, "#DDB274", tie="#0E4A36") if body else ""
    s += f'<g transform="rotate(-6)"><clipPath id="{u}c"><path d="{ball}"/></clipPath><path d="{ball}" fill="#A4551F" stroke="{ink}" stroke-width="14"/>'
    s += f'<g clip-path="url(#{u}c)">'
    s += "".join(f'<circle cx="{-290 + (i * 37) % 590}" cy="{-180 + (i * 71) % 380}" r="3" fill="#5E2A0C" opacity=".35"/>' for i in range(230))
    s += '<path d="M-222,-220 C-180,-80 -180,100 -222,240" stroke="#FFF6E6" stroke-width="32" fill="none"/><path d="M222,-220 C180,-80 180,100 222,240" stroke="#FFF6E6" stroke-width="32" fill="none"/>'
    s += shade(u, f'<path d="{ball}" fill="{{fill}}"/>', 0, 0, 270)
    s += "</g>"
    s += eye(-78, 14, 62, 66, (.55, .1), .40, ink, "#2C7A55", lidc="#8A4316", tilt=9, uid=u + "l")
    s += eye(82, 8, 66, 74, (.45, .05), .16, ink, "#2C7A55", lidc="#8A4316", tilt=-5, uid=u + "r")
    s += brow(-158, -66, -22, -40, 12, 30, "#2A1206") + brow(24, -86, 158, -104, 24, 30, "#2A1206")
    s += f'<path d="M-62,124 C-20,142 50,138 92,98" stroke="{ink}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M84,90 q18,4 20,22" stroke="{ink}" stroke-width="11" fill="none" stroke-linecap="round"/>'
    # toothpick
    s += '<path d="M-58,124 L-138,146" stroke="#F4DDA8" stroke-width="10" stroke-linecap="round"/>'
    # fedora
    s += (f'<path d="M-176,-150 C-190,-290 -120,-352 -58,-330 C-30,-318 20,-318 52,-334 C120,-356 186,-290 172,-150Z" fill="#4A3524" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/>'
          f'<path d="M40,-330 C120,-356 186,-290 172,-150 L70,-150 C96,-220 84,-290 40,-330Z" fill="#2B1D12" opacity=".7"/>'
          f'<path d="M-179,-196 C-60,-168 60,-168 175,-196 L172,-142 C60,-116 -60,-116 -176,-142Z" fill="#FFC42E" stroke="{ink}" stroke-width="9"/>'
          f'<path d="M-318,-128 C-220,-172 -120,-138 0,-134 C120,-138 220,-172 318,-128 C230,-66 110,-84 0,-84 C-110,-84 -230,-66 -318,-128Z" fill="#5C432E" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/>'
          f'<path d="M-296,-128 C-210,-158 -120,-128 0,-124" stroke="#8D6A49" stroke-width="9" fill="none" stroke-linecap="round"/></g>')
    return s


def basketball(u="bk", body=True):
    ink = CH["basketball"]["ink"]
    R = 222
    s = ""
    if body:
        s += (f'<path d="M-400,560 C-390,380 -310,300 -170,230 L170,230 C310,300 390,380 400,560Z" fill="#FFF3E2" stroke="{ink}" stroke-width="12"/>'
              f'<path d="M-250,560 L-220,262 L-140,226 L-60,560Z" fill="#FF8A1F"/><path d="M250,560 L220,262 L140,226 L60,560Z" fill="#E06A0C"/>'
              f'<path d="M-150,224 C-80,330 80,330 150,224" fill="none" stroke="#FF8A1F" stroke-width="22"/>')
    s += f'<g transform="rotate(5)"><clipPath id="{u}c"><circle r="{R}"/></clipPath><circle r="{R}" fill="#F47B20" stroke="{ink}" stroke-width="14"/><g clip-path="url(#{u}c)">'
    s += "".join(f'<circle cx="{-R + (i * 41) % (2 * R)}" cy="{-R + (i * 67) % (2 * R)}" r="2.8" fill="#A5430A" opacity=".4"/>' for i in range(260))
    s += f'<g fill="none" stroke="{ink}" stroke-width="11"><path d="M0,-230 V230 M-230,34 C-100,64 100,64 230,34"/><path d="M-176,-190 C-84,-80 -84,110 -176,190 M176,-190 C84,-80 84,110 176,190"/></g>'
    s += shade(u, f'<circle r="{R}" fill="{{fill}}"/>', 0, 0, R)
    s += "</g>"
    s += eye(-76, -8, 66, 76, (.15, -.05), .0, ink, "#5B2FD0", uid=u + "l", pr=.46) + eye(78, -8, 66, 76, (.05, -.05), .0, ink, "#5B2FD0", uid=u + "r", pr=.46)
    s += brow(-150, -104, -30, -112, 26, 26, "#2B1108") + brow(32, -112, 152, -104, 26, 26, "#2B1108")
    m = "M-92,96 C-50,112 50,112 92,96 C84,178 40,196 0,196 C-40,196 -84,178 -92,96Z"
    s += (f'<clipPath id="{u}m"><path d="{m}"/></clipPath><path d="{m}" fill="#4A0F14" stroke="{ink}" stroke-width="12" stroke-linejoin="round"/>'
          f'<g clip-path="url(#{u}m)"><path d="M-100,86 H100 V124 C50,136 -50,136 -100,124Z" fill="#FFFDF7"/><ellipse cx="8" cy="194" rx="58" ry="34" fill="#E5484F"/></g>')
    # headband
    s += (f'<path d="M-203,-104 C-120,-150 120,-150 203,-104 L176,-160 C110,-206 -110,-206 -176,-160Z" fill="#FFF8EE" stroke="{ink}" stroke-width="12" stroke-linejoin="round"/>'
          f'<path d="M-194,-124 C-110,-172 110,-172 194,-124" stroke="#5B2FD0" stroke-width="16" fill="none"/>')
    # headphones + mic
    s += (f'<path d="M-232,-10 C-250,-330 250,-330 232,-10" fill="none" stroke="{ink}" stroke-width="44"/><path d="M-232,-10 C-250,-330 250,-330 232,-10" fill="none" stroke="#3B3F55" stroke-width="22"/>'
          f'<path d="M-214,-120 C-180,-268 -80,-262 0,-258" fill="none" stroke="#8C93B5" stroke-width="7" stroke-linecap="round"/>'
          f'<rect x="-282" y="-66" width="84" height="146" rx="40" fill="#2A2D40" stroke="{ink}" stroke-width="12"/><rect x="198" y="-66" width="84" height="146" rx="40" fill="#1D2030" stroke="{ink}" stroke-width="12"/>'
          f'<rect x="-262" y="-36" width="22" height="86" rx="11" fill="#FF8A1F"/><rect x="240" y="-36" width="22" height="86" rx="11" fill="#FF8A1F"/>'
          f'<path d="M-240,74 C-236,180 -190,214 -120,210" fill="none" stroke="{ink}" stroke-width="20"/><path d="M-240,74 C-236,180 -190,214 -120,210" fill="none" stroke="#3B3F55" stroke-width="8"/>'
          f'<ellipse cx="-104" cy="208" rx="40" ry="27" fill="#23263A" stroke="{ink}" stroke-width="10"/><path d="M-124,200 h38 M-126,212 h42" stroke="#6D739A" stroke-width="5"/></g>')
    return s


def baseball(u="bb", body=True):
    ink = CH["baseball"]["ink"]
    R = 222
    s = ""
    if body:
        s += (f'<path d="M-400,560 C-390,380 -310,300 -170,230 L170,230 C310,300 390,380 400,560Z" fill="#F6EFDF" stroke="{ink}" stroke-width="12"/>'
              + "".join(f'<path d="M{x},{240 + abs(x) * .28} V560" stroke="#27407A" stroke-width="7"/>' for x in range(-360, 361, 60))
              + f'<path d="M-150,226 C-110,300 -40,330 0,400 C40,330 110,300 150,226" fill="none" stroke="#C2282D" stroke-width="24"/>')
    s += f'<g transform="rotate(-5)"><clipPath id="{u}c"><circle r="{R}"/></clipPath><circle r="{R}" fill="#FBF3E2" stroke="{ink}" stroke-width="14"/><g clip-path="url(#{u}c)">'
    for sg in (-1, 1):
        s += f'<path d="M{sg * 236},-190 C{sg * 128},-90 {sg * 128},90 {sg * 236},190" stroke="#D9C9A8" stroke-width="7" fill="none"/>'
        for k in range(13):
            t = k / 12
            a = (1 - t) ** 3 * -190 + 3 * (1 - t) ** 2 * t * -90 + 3 * (1 - t) * t * t * 90 + t ** 3 * 190
            b = (1 - t) ** 3 * 236 + 3 * (1 - t) ** 2 * t * 128 + 3 * (1 - t) * t * t * 128 + t ** 3 * 236
            s += f'<path d="M{sg * (b - 21):.0f},{a - 15:.0f} L{sg * b:.0f},{a:.0f} L{sg * (b + 21):.0f},{a - 15:.0f}" stroke="#D4232B" stroke-width="8.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    s += shade(u, f'<circle r="{R}" fill="{{fill}}"/>', 0, 0, R, dark=.42)
    s += "</g>"
    s += eye(-64, 6, 58, 66, (.85, .05), .30, ink, "#27539E", lidc="#EBDCBC", uid=u + "l") + eye(76, 6, 58, 66, (.85, .05), .30, ink, "#27539E", lidc="#EBDCBC", uid=u + "r")
    s += brow(-130, -72, -14, -66, 16, 26, "#3A2418") + brow(28, -84, 146, -96, 22, 26, "#3A2418")
    s += f'<path d="M-58,122 C-10,156 62,146 98,100" stroke="{ink}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M90,92 q18,2 22,20" stroke="{ink}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    s += '<ellipse cx="-124" cy="96" rx="30" ry="18" fill="#F08C7A" opacity=".55"/><ellipse cx="138" cy="86" rx="26" ry="17" fill="#F08C7A" opacity=".55"/>'
    # cap
    s += (f'<path d="M-212,-86 C-226,-250 -110,-318 6,-318 C124,-318 224,-248 210,-92 C80,-140 -80,-138 -212,-86Z" fill="#1D3772" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/>'
          f'<path d="M80,-306 C180,-280 220,-200 210,-92 C170,-108 140,-116 110,-120 C140,-190 130,-260 80,-306Z" fill="#0E1D45" opacity=".75"/>'
          f'<path d="M4,-318 C-50,-280 -78,-200 -80,-128 M4,-318 C60,-280 88,-200 90,-126" stroke="#12244F" stroke-width="6" fill="none"/>'
          f'<circle cx="4" cy="-320" r="16" fill="#C2282D" stroke="{ink}" stroke-width="8"/>'
          f'<path d="M-222,-84 C-130,-150 130,-154 214,-92 C300,-74 318,-44 296,-30 C190,-92 -60,-98 -222,-84Z" fill="#C2282D" stroke="{ink}" stroke-width="12" stroke-linejoin="round"/>'
          f'<text x="4" y="-158" text-anchor="middle" font-family="oleo-script-swash-caps" font-size="132" fill="#FFF6E6" stroke="{ink}" stroke-width="10" paint-order="stroke">9</text>')
    # pencil behind the seam
    s += (f'<g transform="translate(-216,-66) rotate(-62)"><rect x="-20" y="-15" width="190" height="30" fill="#FFC93C" stroke="{ink}" stroke-width="9"/><path d="M170,-15 L212,0 L170,15Z" fill="#F3D9A8" stroke="{ink}" stroke-width="9" stroke-linejoin="round"/>'
          f'<path d="M198,-5 L212,0 L198,5Z" fill="{ink}"/><rect x="-48" y="-15" width="30" height="30" rx="6" fill="#F28B9A" stroke="{ink}" stroke-width="9"/></g></g>')
    return s


def _soccer_ball(R, u):
    phi = (1 + 5 ** .5) / 2
    V = [v for a in (-1, 1) for b in (-phi, phi) for v in ((0, a, b), (a, b, 0), (b, 0, a))]
    n = math.sqrt(1 + phi * phi)
    V = [tuple(c / n for c in v) for v in V]
    d = lambda p, q: math.dist(p, q)
    m = min(d(V[0], v) for v in V[1:])
    nb = {i: [j for j in range(12) if j != i and d(V[i], V[j]) < m * 1.05] for i in range(12)}
    face = next([0, j, k] for j in nb[0] for k in nb[0] if k in nb[j])
    f = [sum(V[i][c] for i in face) for c in range(3)]
    fl = math.sqrt(sum(c * c for c in f))
    z = [c / fl for c in f]
    up = V[face[0]]
    dp = sum(a * b for a, b in zip(up, z))
    y = [a - dp * b for a, b in zip(up, z)]
    yl = math.sqrt(sum(c * c for c in y))
    y = [c / yl for c in y]
    x = [y[1] * z[2] - y[2] * z[1], y[2] * z[0] - y[0] * z[2], y[0] * z[1] - y[1] * z[0]]
    rot = lambda p: (sum(a * b for a, b in zip(p, x)), sum(a * b for a, b in zip(p, y)), sum(a * b for a, b in zip(p, z)))
    V = [rot(v) for v in V]
    a, b = math.radians(-14), math.radians(-10)

    def spin(p):
        X, Y, Z = p
        X, Z = X * math.cos(a) + Z * math.sin(a), -X * math.sin(a) + Z * math.cos(a)
        Y, Z = Y * math.cos(b) - Z * math.sin(b), Y * math.sin(b) + Z * math.cos(b)
        return X, Y, Z
    V = [spin(v) for v in V]

    def arc(p, q, k=9):
        out = []
        for i in range(k + 1):
            t = i / k
            w = [p[c] + (q[c] - p[c]) * t for c in range(3)]
            wl = math.sqrt(sum(c * c for c in w))
            out.append([c / wl for c in w])
        return out
    third = lambda i, j: [V[i][c] + (V[j][c] - V[i][c]) * .345 for c in range(3)]
    s = ""
    for i in range(12):
        for j in nb[i]:
            if j > i:
                pts = [p for p in arc(third(i, j), third(j, i)) if p[2] > -.05]
                if len(pts) > 1:
                    s += '<path d="M' + " L".join(f"{p[0] * R:.1f},{-p[1] * R:.1f}" for p in pts) + '" fill="none" stroke="#10131F" stroke-width="7"/>'
    for i in range(12):
        ns = nb[i]
        order = [ns[0]]
        while len(order) < 5:
            order.append(next(j for j in ns if j in nb[order[-1]] and j not in order))
        ring = []
        for k in range(5):
            ring += arc(third(i, order[k]), third(i, order[(k + 1) % 5]))
        if V[i][2] > -.32:
            pts = [(p[0] * R, -p[1] * R) if p[2] > 0 else tuple(R * 1.05 * c / math.hypot(p[0], p[1]) * sg for c, sg in ((p[0], 1), (p[1], -1))) for p in ring]
            s += f'<path d="{P(pts)}" fill="#141824"/>'
    return s


def soccer(u="sc", body=True):
    ink = CH["soccer"]["ink"]
    R = 222
    s = coat("#8A6A45", "#4B3520", ink, "#A98456", tie="#FFE03A") if body else ""
    if body:
        s += f'<path d="M-420,560 C-410,360 -330,270 -190,230 L-245,160" fill="none"/>'
    s += f'<g transform="rotate(4)"><clipPath id="{u}c"><circle r="{R}"/></clipPath><circle r="{R}" fill="#FDFDFB" stroke="{ink}" stroke-width="14"/><g clip-path="url(#{u}c)">' + _soccer_ball(R, u)
    s += shade(u, f'<circle r="{R}" fill="{{fill}}"/>', 0, 0, R, dark=.42) + "</g>"
    s += eye(-84, 4, 54, 62, (.25, .1), .22, ink, "#1463F3", lidc="#D7DCE8", uid=u + "l")
    s += brow(-146, -74, -34, -62, 16, 26, "#1A1410")
    # deerstalker
    ck = f'<pattern id="{u}k" width="56" height="56" patternUnits="userSpaceOnUse" patternTransform="rotate(8)"><rect width="56" height="56" fill="#B98A54"/><rect width="28" height="56" fill="#6B4726" opacity=".45"/><rect width="56" height="28" fill="#6B4726" opacity=".45"/><path d="M42,0 V56 M0,42 H56" stroke="#F1D9A8" stroke-width="3" opacity=".7"/></pattern>'
    s += ck
    s += (f'<path d="M-206,-92 C-214,-250 -110,-330 0,-330 C110,-330 214,-250 206,-92 C80,-132 -80,-132 -206,-92Z" fill="url(#{u}k)" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/>'
          f'<path d="M70,-318 C170,-286 212,-210 206,-92 C176,-102 146,-110 116,-114 C146,-180 130,-262 70,-318Z" fill="#2A180A" opacity=".42"/>'
          f'<path d="M-150,-110 C-160,-220 -100,-300 -20,-326 C-70,-250 -86,-180 -78,-122Z" fill="url(#{u}k)" stroke="{ink}" stroke-width="9"/><path d="M150,-110 C160,-220 100,-300 20,-326 C70,-250 86,-180 78,-122Z" fill="url(#{u}k)" stroke="{ink}" stroke-width="9"/>'
          f'<path d="M-6,-322 C-60,-352 -72,-318 -8,-312 M6,-322 C60,-352 72,-318 8,-312" fill="#FFE03A" stroke="{ink}" stroke-width="9" stroke-linejoin="round"/><circle cy="-318" r="13" fill="#FFE03A" stroke="{ink}" stroke-width="8"/>'
          f'<path d="M-222,-86 C-120,-146 120,-146 222,-86 C190,-44 90,-82 0,-82 C-90,-82 -190,-44 -222,-86Z" fill="url(#{u}k)" stroke="{ink}" stroke-width="12" stroke-linejoin="round"/>')
    # magnifier over the right eye (the eye is drawn bigger inside the lens)
    s += (f'<path d="M150,108 L262,250" stroke="{ink}" stroke-width="50" stroke-linecap="round"/><path d="M150,108 L262,250" stroke="#7A4A22" stroke-width="28" stroke-linecap="round"/><path d="M146,112 L256,250" stroke="#B4783F" stroke-width="7" stroke-linecap="round"/>'
          f'<circle cx="84" cy="16" r="120" fill="{ink}"/><circle cx="84" cy="16" r="110" fill="#FFE03A"/><circle cx="84" cy="16" r="96" fill="{ink}"/><circle cx="84" cy="16" r="89" fill="#DDEBFA"/>')
    s += eye(84, 16, 74, 78, (-.05, .05), .0, ink, "#1463F3", uid=u + "r", pr=.56)
    s += '<path d="M14,-22 C24,-52 48,-68 76,-70" stroke="#fff" stroke-width="13" stroke-linecap="round" fill="none" opacity=".95"/>'
    s += f'<path d="M-96,130 C-70,150 -20,164 24,158" stroke="{ink}" stroke-width="13" fill="none" stroke-linecap="round"/></g>'
    return s


def hockey(u="hk", body=True):
    ink = CH["hockey"]["ink"]
    s = ""
    if body:
        s += (f'<path d="M-420,560 C-410,360 -330,280 -190,220 L190,220 C330,280 410,360 420,560Z" fill="#E3262F" stroke="{ink}" stroke-width="12"/>'
              f'<path d="M70,220 L190,220 C330,280 410,360 420,560 L160,560Z" fill="#8E0F18" opacity=".6"/><path d="M-420,470 C-200,430 200,430 420,470 L420,520 C200,480 -200,480 -420,520Z" fill="#fff"/>'
              f'<path d="M-170,206 C-90,300 90,300 170,206 L200,236 C110,350 -110,350 -200,236Z" fill="#fff" stroke="{ink}" stroke-width="11"/>')
    side = "M-262,-70 L-262,110 C-262,190 -140,236 0,236 C140,236 262,190 262,110 L262,-70Z"
    s += f'<g transform="rotate(-4)"><clipPath id="{u}c"><path d="{side}"/></clipPath><path d="{side}" fill="#2D3644" stroke="{ink}" stroke-width="14" stroke-linejoin="round"/><g clip-path="url(#{u}c)">'
    for row in range(9):   # knurled edge
        for k in range(-13, 14):
            a = k / 13 * math.pi / 2
            x, yy = 262 * math.sin(a), -40 + row * 30 + 64 * math.cos(a) - 30
            if abs(x) > 176 or row > 6:
                s += f'<path d="M{x:.0f},{yy:.0f} l{11 * math.cos(a) + 2:.0f},11 l{-(11 * math.cos(a) + 2):.0f},11 l{-(11 * math.cos(a) + 2):.0f},-11Z" fill="#475366" opacity=".7"/>'
    s += (f'<linearGradient id="{u}g" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".10"/><stop offset=".2" stop-color="#fff" stop-opacity=".22"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient>'
          f'<path d="{side}" fill="url(#{u}g)"/></g>')
    s += f'<ellipse cy="-70" rx="262" ry="92" fill="#3E4A5C" stroke="{ink}" stroke-width="13"/>'
    # black eye + eyes
    s += '<ellipse cx="86" cy="40" rx="98" ry="92" fill="#7A3FA0" opacity=".85"/><ellipse cx="92" cy="50" rx="86" ry="78" fill="#4E1F78" opacity=".55"/>'
    s += eye(-84, 24, 62, 70, (.25, 0), .10, ink, "#17A2CC", lidc="#2D3644", tilt=6, uid=u + "l") + eye(80, 32, 58, 58, (-.1, 0), .36, ink, "#17A2CC", low=.16, lidc="#6A3492", tilt=-6, uid=u + "r")
    s += brow(-160, -58, -26, -36, 12, 30, "#0E141D") + brow(24, -30, 156, -50, 12, 30, "#0E141D")
    m = "M-112,120 C-50,140 60,140 118,112 C112,186 60,214 4,214 C-54,214 -104,188 -112,120Z"
    s += (f'<clipPath id="{u}m"><path d="{m}"/></clipPath><path d="{m}" fill="#3B0C12" stroke="{ink}" stroke-width="12" stroke-linejoin="round"/><g clip-path="url(#{u}m)">'
          + "".join(f'<rect x="{x}" y="112" width="42" height="52" rx="8" fill="#FFFDF5" stroke="{ink}" stroke-width="5"/>' for x in (-114, -70, 20, 64))
          + '<ellipse cx="6" cy="216" rx="58" ry="30" fill="#E5484F"/></g>')
    # plaster
    s += f'<g transform="translate(-176,118) rotate(-32)"><rect x="-52" y="-19" width="104" height="38" rx="18" fill="#F1C08E" stroke="{ink}" stroke-width="8"/><rect x="-17" y="-19" width="34" height="38" fill="#FBE2C4"/></g>'
    # beanie
    s += (f'<path d="M-238,-84 C-250,-250 -130,-330 0,-330 C130,-330 250,-250 238,-84 C100,-130 -100,-130 -238,-84Z" fill="#E3262F" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/>'
          f'<clipPath id="{u}b"><path d="M-238,-84 C-250,-250 -130,-330 0,-330 C130,-330 250,-250 238,-84 C100,-130 -100,-130 -238,-84Z"/></clipPath><g clip-path="url(#{u}b)"><path d="M-260,-206 C-100,-268 100,-268 260,-206 L260,-166 C100,-228 -100,-228 -260,-166Z" fill="#fff"/><path d="M90,-330 C200,-290 250,-200 240,-80 L150,-110 C176,-190 160,-270 90,-330Z" fill="#4A0509" opacity=".4"/></g>'
          f'<path d="M-256,-66 C-262,-130 -240,-138 -226,-140 C-90,-188 90,-188 226,-140 C240,-138 262,-130 256,-66 C100,-116 -100,-116 -256,-66Z" fill="#FFFFFF" stroke="{ink}" stroke-width="13" stroke-linejoin="round"/>'
          + "".join(f'<path d="M{x},{-166 + abs(x) ** 1.6 / 210:.0f} v42" stroke="#B9C7D6" stroke-width="7" stroke-linecap="round"/>' for x in range(-200, 201, 40))
          + f'<circle cy="-346" r="54" fill="#fff" stroke="{ink}" stroke-width="12"/><path d="M-26,-360 l16,14 M10,-374 l4,20 M20,-338 l20,-6 M-20,-326 l12,-12" stroke="#B9C7D6" stroke-width="8" stroke-linecap="round"/></g>')
    return s


HOST = dict(football=football, basketball=basketball, baseball=baseball, soccer=soccer, hockey=hockey)


def rays(cx, cy, r, n, c, op):
    s = ""
    for i in range(n):
        a, b = 2 * math.pi * i / n, 2 * math.pi * (i + .5) / n
        s += f'<path d="M{cx},{cy} L{cx + r * math.cos(a):.0f},{cy + r * math.sin(a):.0f} L{cx + r * math.cos(b):.0f},{cy + r * math.sin(b):.0f}Z" fill="{c}" opacity="{op}"/>'
    return s


def avatar(k):
    c = CH[k]
    dy, sc = {"football": (452, .98), "basketball": (440, 1.04), "baseball": (462, 1.04), "soccer": (462, 1.02), "hockey": (470, .94)}[k]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="800" viewBox="0 0 800 800"><defs><radialGradient id="bg" cx=".5" cy=".42" r=".72"><stop offset="0" stop-color="{c["bg"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></radialGradient></defs>'
            f'<rect width="800" height="800" fill="url(#bg)"/>' + rays(400, 400, 760, 14, "#fff", .06) +
            f'<circle cx="400" cy="420" r="338" fill="{c["hi"]}" opacity=".20"/><g transform="translate(400,{dy}) scale({sc})">{HOST[k](k[:2])}</g></svg>')


# ------------------------------------------------------------------ banner worlds (2560x1440, strip y 508-932, safe x 507-2053)
def crowd(y0, y1, cols, seed, step=30, r=11):
    s, i = "", seed
    y = y0
    while y < y1:
        for x in range(0, 2580, step):
            i = (i * 1103515245 + 12345) % 2147483648
            if i % 5:
                s += f'<circle cx="{x + i % 13}" cy="{y + i % 9}" r="{r}" fill="{cols[i // 7 % len(cols)]}"/>'
        y += step
    return s


def lights(xs, y, c="#FFF7D6"):
    s = ""
    for n, x in enumerate(xs):
        s += (f'<radialGradient id="lg{n}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="520"><stop offset="0" stop-color="{c}" stop-opacity=".75"/><stop offset=".3" stop-color="{c}" stop-opacity=".18"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
              f'<rect x="{x - 520}" y="{y - 520}" width="1040" height="1040" fill="url(#lg{n})"/>' +
              "".join(f'<circle cx="{x + dx}" cy="{y + dyy}" r="13" fill="#FFFDEE"/>' for dx in (-60, -20, 20, 60) for dyy in (-20, 20)))
    return s


def world(k):
    c = CH[k]
    if k == "football":
        s = f'<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#041310"/><stop offset="1" stop-color="#0F5A41"/></linearGradient><rect width="2560" height="1440" fill="url(#sky)"/>'
        s += crowd(330, 800, ["#0B3A2B", "#13523C", "#1B6A4E", "#C59A3A", "#0A2D22"], 7) + '<rect y="790" width="2560" height="26" fill="#062419"/>'
        s += '<rect y="812" width="2560" height="640" fill="#1E8A50"/>'
        for i in range(-9, 10):
            x0, x1 = 1280 + i * 150, 1280 + i * 560
            if i % 2:
                s += f'<path d="M{x0},812 L{x0 + 150},812 L{x1 + 560},1440 L{x1},1440Z" fill="#23975A"/>'
            s += f'<path d="M{x0 - 3},812 L{x0 + 3},812 L{x1 + 12},1440 L{x1 - 12},1440Z" fill="#F5F7EA" opacity=".85"/>'
        s += '<g stroke="#FFC42E" stroke-width="20" fill="none" stroke-linecap="round"><path d="M2270,812 V640 M2110,640 H2430 M2110,640 V330 M2430,640 V330"/></g>'
        return s + lights([300, 1000, 1700, 2380], 170)
    if k == "basketball":
        s = '<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#0B0526"/><stop offset="1" stop-color="#4B2BB5"/></linearGradient><rect width="2560" height="1440" fill="url(#sky)"/>'
        s += crowd(300, 800, ["#26127A", "#371C98", "#4B2BB5", "#FF8A1F", "#1C0D5C"], 11)
        s += '<rect y="800" width="2560" height="640" fill="#D98B43"/>' + "".join(
            f'<path d="M{1280 + i * 70},800 L{1280 + i * 300},1440" stroke="#A9602380" stroke-width="5"/>' for i in range(-30, 31))
        s += '<g fill="none" stroke="#FFF3E2" stroke-width="12"><path d="M0,860 H2560"/><path d="M1700,860 C1700,1180 2560,1300 2700,1300"/><ellipse cx="500" cy="1130" rx="420" ry="120"/></g>'
        s += ('<g><path d="M2420,800 V470 L2300,470" stroke="#20123F" stroke-width="34" fill="none"/><rect x="2130" y="330" width="250" height="190" rx="10" fill="#F7F4FF" stroke="#120A24" stroke-width="12"/><rect x="2200" y="410" width="110" height="80" fill="none" stroke="#FF8A1F" stroke-width="10"/>'
              '<path d="M2180,520 L2204,640 L2306,640 L2330,520 M2200,545 L2290,640 M2310,545 L2220,640 M2188,560 H2322 M2196,600 H2314" stroke="#fff" stroke-width="7" fill="none"/><ellipse cx="2255" cy="520" rx="80" ry="15" fill="none" stroke="#FF5A1F" stroke-width="13"/></g>')
        return s + lights([260, 1280, 2000], 150, "#E9DBFF")
    if k == "baseball":
        s = '<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#3A0A24"/><stop offset=".45" stop-color="#B02A35"/><stop offset="1" stop-color="#FFB35A"/></linearGradient><rect width="2560" height="1440" fill="url(#sky)"/>'
        s += '<circle cx="2140" cy="600" r="150" fill="#FFE3A0"/><rect y="622" width="2560" height="170" fill="#4A0C1C"/>' + crowd(640, 790, ["#5A1020", "#7A1828", "#3E0A18", "#E9A24D"], 5)
        s += '<rect y="780" width="2560" height="90" fill="#12402E"/><rect y="776" width="2560" height="14" fill="#FFD977"/>'
        s += '<rect y="868" width="2560" height="600" fill="#2E8B4B"/>' + "".join(f'<path d="M{1280 + i * 160},868 L{1280 + (i + 1) * 160},868 L{1280 + (i + 1) * 520},1440 L{1280 + i * 520},1440Z" fill="#37994F"/>' for i in range(-9, 9, 2))
        s += '<path d="M1280,930 L2240,1160 L1280,1500 L320,1160Z" fill="#C98247"/><path d="M1280,985 L1960,1160 L1280,1400 L600,1160Z" fill="#3BA056"/><g fill="#FFFDF2"><path d="M1280,958 l34,13 -34,13 -34,-13Z"/><path d="M2100,1146 l44,16 -44,16 -44,-16Z"/><path d="M460,1146 l44,16 -44,16 -44,-16Z"/></g><ellipse cx="1280" cy="1180" rx="120" ry="34" fill="#C98247"/>'
        s += '<g stroke="#2A0A18" stroke-width="18"><path d="M210,790 V330 M2420,790 V330"/></g>'
        return s + lights([210, 2420], 300)
    if k == "soccer":
        s = '<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#041238"/><stop offset="1" stop-color="#1463F3"/></linearGradient><rect width="2560" height="1440" fill="url(#sky)"/>'
        s += crowd(300, 800, ["#0A2A78", "#0F3FAE", "#1B5BE0", "#FFE03A", "#FFFFFF", "#082060"], 23)
        s += '<rect y="800" width="2560" height="640" fill="#189A4A"/>' + "".join(f'<path d="M{1280 + i * 170},800 L{1280 + (i + 1) * 170},800 L{1280 + (i + 1) * 520},1440 L{1280 + i * 520},1440Z" fill="#1FAA54"/>' for i in range(-9, 9, 2))
        s += '<g fill="none" stroke="#fff" stroke-width="12"><path d="M0,846 H2560"/><path d="M1500,846 L1180,1200 H2900"/></g>'
        net = "".join(f'<path d="M{x},420 V846" />' for x in range(1960, 2520, 32)) + "".join(f'<path d="M1950,{y} H2510"/>' for y in range(430, 846, 32))
        s += f'<g stroke="#fff" stroke-width="4" opacity=".55">{net}</g><path d="M1940,850 V410 H2520 V850" fill="none" stroke="#fff" stroke-width="24" stroke-linejoin="round"/>'
        return s + lights([260, 1000, 1700, 2380], 160)
    s = '<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#08324A"/><stop offset="1" stop-color="#2FA3C7"/></linearGradient><rect width="2560" height="1440" fill="url(#sky)"/>'
    s += crowd(280, 660, ["#0D4763", "#136184", "#1E8FB4", "#E3262F", "#FFFFFF", "#0A3850"], 31)
    s += '<rect y="560" width="2560" height="150" fill="#CDEFF8" opacity=".32"/>' + "".join(f'<path d="M{x},560 V710" stroke="#fff" stroke-width="7" opacity=".7"/>' for x in range(80, 2560, 240))
    s += '<rect y="706" width="2560" height="120" fill="#F7FCFF"/><rect y="700" width="2560" height="16" fill="#E3262F"/><rect y="800" width="2560" height="26" fill="#FFD23A"/>'
    s += '<rect y="826" width="2560" height="640" fill="#E4F6FB"/><path d="M2060,826 L2240,826 L2560,1160 L2560,1440 L2420,1440Z" fill="#E3262F"/><path d="M330,826 L420,826 L60,1440 L-180,1440Z" fill="#1C63C4"/>'
    s += '<ellipse cx="1280" cy="1160" rx="620" ry="180" fill="none" stroke="#1C63C4" stroke-width="14"/><g stroke="#fff" stroke-width="7" opacity=".9" fill="none"><path d="M300,1010 q300,60 640,-20 M1500,930 q300,70 620,10 M700,1300 q300,-60 700,30"/></g>'
    s += '<g stroke="#9ED6E6" stroke-width="7" fill="none"><path d="M1180,1440 L1240,1330 L1200,1260 L1290,1180 M1240,1330 L1340,1310 L1400,1240 M1200,1260 L1110,1230"/></g>'
    return s + lights([420, 1280, 2140], 130, "#EAFBFF")


def banner(k):
    c = CH[k]
    hx, hy, hs = {"football": (745, 768, .60), "basketball": (745, 764, .62), "baseball": (745, 772, .62), "soccer": (745, 772, .61), "hockey": (745, 786, .56)}[k]
    x = 985
    l1, l2 = c["name"]
    f1, f2 = c["fs"]
    y1, y2 = 660, 660 + f2 * {"hockey": .80, "baseball": .86}.get(k, .98)
    up = k in ("hockey", "soccer")
    t = lambda q: q.upper() if up else q
    st = f'font-family="{c["font"]}" letter-spacing="{c["ls"]}" paint-order="stroke" stroke="{c["ink"]}" stroke-width="26" stroke-linejoin="round"'
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 2560 1440">{world(k)}'
         f'<linearGradient id="dk" x2="1" y2="0"><stop stop-color="{c["bg2"]}" stop-opacity=".25"/><stop offset=".28" stop-color="{c["bg2"]}" stop-opacity=".88"/><stop offset=".68" stop-color="{c["bg2"]}" stop-opacity=".82"/><stop offset=".86" stop-color="{c["bg2"]}" stop-opacity=".05"/></linearGradient>'
         f'<rect width="2560" height="1440" fill="url(#dk)"/>'
         f'<g transform="translate({hx},{hy}) scale({hs})"><circle r="350" cy="-40" fill="{c["hi"]}" opacity=".18"/>{HOST[k]("n" + k[:2])}</g>'
         f'<rect y="1076" width="2560" height="364" fill="{c["bg2"]}"/><rect y="1076" width="2560" height="30" fill="{c["hi"]}"/><rect y="1106" width="2560" height="12" fill="{c["ink"]}"/>'
         + "".join(f'<rect x="{q}" y="1160" width="560" height="300" rx="26" fill="{c["bg"]}" opacity=".45"/>' for q in range(-250, 2560, 620)) +
         f'<g {st} fill="{c["ink"]}" transform="translate(8,10)"><text x="{x}" y="{y1}" font-size="{f1}">{t(l1)}</text><text x="{x}" y="{y2:.0f}" font-size="{f2}">{t(l2)}</text></g>'
         f'<g {st}><text id="t1" x="{x}" y="{y1}" font-size="{f1}" fill="{c["txt"]}">{t(l1)}</text><text id="t2" x="{x}" y="{y2:.0f}" font-size="{f2}" fill="{c["hi"] if k != "hockey" else "#FFD23A"}">{t(l2)}</text></g>'
         f'<g id="tg"><text x="{x + 4}" y="{y2 + 84:.0f}" font-family="barlow-condensed" font-weight="700" font-size="58" fill="#fff" paint-order="stroke" stroke="{c["ink"]}" stroke-width="12" stroke-linejoin="round">{c["tag"]}</text></g></svg>')
    return s


def page(svg):
    css = "".join(f"@font-face{{font-family:'{f.stem}';src:url(data:font/woff2;base64,{base64.b64encode(f.read_bytes()).decode()});}}" for f in FONTS.glob("*.woff2"))
    return f"<!doctype html><meta charset=utf-8><style>{css}*{{margin:0}}svg{{display:block}}</style>{svg}"


def main(out):
    from playwright.sync_api import sync_playwright
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for k in CH:
            for kind, svg, w, h in (("avatar", avatar(k), 800, 800), ("banner", banner(k), 2560, 1440)):
                pg = b.new_page(viewport={"width": w, "height": h})
                pg.set_content(page(svg))
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(150)
                if kind == "banner":   # everything important must sit inside the mobile safe area (507..2053 x 508..932)
                    for i in ("t1", "t2", "tg"):
                        q = pg.evaluate(f"(()=>{{const r=document.getElementById('{i}').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom].map(Math.round)}})()")
                        print(k, i, q, "" if q[0] >= 507 and q[2] <= 2053 and q[3] <= 940 else "OUTSIDE SAFE AREA")
                pg.screenshot(path=str(out / f"{k}-{kind}.png"))
                pg.close()
        b.close()


if __name__ == "__main__":
    main(sys.argv[1])
