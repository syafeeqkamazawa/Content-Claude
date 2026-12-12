"""Roborock F25 RT Gen 2 — "Unboxing Day" / "Cleaning Day" (owner, 12 Dec).

Owner: no speech in these clips, the video is a written explanation only — every USP from the product-page screenshots,
premium/exclusive motion type that suits the product, no background music (he adds his own), smooth cuts, no women in
any shot. Look after the owner's reference (src/tikdl.mp4): a light paper page, the footage in a rounded card at the top,
the explanation below it with one keyword in red and thin line drawings that draw themselves.

Layout: the footage "stage" morphs between FULL (whole frame, white type on a soft shade) and CARD (rounded card at the
top, paper page below with kicker / headline / sub / line diagram). Type: Michroma (wide caps, kickers and titles), Sora
(headlines, numbers), Manrope (sub lines) — all OFL. Colours from the product: graphite ink, warm paper, Roborock red.

python3 tools/rr.py u|c   -> writes ../roborock-f25-<name>/index.html (shots copied into its assets/shots/)
"""
import html, json, re, shutil, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from shots import SHOTS
from beats import BEATS, PROJ, TITLE

D = Path(__file__).resolve().parent.parent
XF = 0.3                      # crossfade between shots
PAPER, INK, RED, MUTE = "#ECEAE4", "#141414", "#E1251B", "#5E5E5E"
CS = 968 / 1080                # card scale; the card shows a 1080 x CH window of the frame at top 118, left 56
CH = round(872 / CS)


def FULL(c=0):
    return {"x": 0, "y": 0, "scale": 1, "clipPath": "inset(0px 0px 0px 0px round 0px)"}


def CARD(f=0.5):
    c = round((1920 - CH) * f)
    return {"x": 56, "y": round(118 - c * CS, 2), "scale": CS, "clipPath": f"inset({c}px 0px {1920 - CH - c}px 0px round {round(40 / CS, 1)}px)"}


def focus(b):
    p = b.get("pos", {}).get(b["shots"][0], "50% 50%")
    return int(p.split()[1].rstrip("%")) / 100


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


def rich(s, cls="w"):
    """'Kuasa *20,000 Pa*' -> masked word spans, starred words in red."""
    out = []
    for k, part in enumerate(re.split(r"(\*[^*]+\*)", s)):
        if not part:
            continue
        hot = part.startswith("*")
        m = re.match(r"^([,.!?;:]+)(.*)$", part, re.S)
        if m and out:              # punctuation right after a red keyword sticks to it (no stray space)
            out[-1] = out[-1][:-len("</span></span>")] + html.escape(m.group(1)) + "</span></span>"
            part = m.group(2)
        for w in part.strip("*").split():
            out.append(f'<span class="m"><span class="{cls}{" hot" if hot else ""}">{html.escape(w)}</span></span>')
    return " ".join(out)


# ── line diagrams (thin strokes, pathLength=1 so the draw-on is one tween) ─────────────────────────────────────────────
def P(d, cls="dr", extra=""):
    return f'<path class="{cls}" pathLength="1" d="{d}" {extra}/>'


def svg(inner, w=860, h=200):
    return f'<svg class="dia" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{inner}</svg>'


def T(x, y, s, size=30, cls="dt", anchor="start", fam="Sora", weight=600, fill=INK):
    return (f'<text class="{cls}" x="{x}" y="{y}" font-family="{fam}" font-weight="{weight}" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}">{s}</text>')


def CNT(x, y, to, fmt, size=96, unit="", anchor="start", dec=0):
    return (f'<text class="dt cnt" data-to="{to}" data-dec="{dec}" data-fmt="{fmt}" x="{x}" y="{y}" font-family="Sora" '
            f'font-weight="700" font-size="{size}" fill="{INK}" text-anchor="{anchor}">0{unit}</text>')


def dia(kind, a):
    if kind == "box":       # isometric box with its three dimensions
        return svg(P("M300 60 L430 20 L620 70 L490 110 Z") + P("M300 60 L300 170 L490 200 L490 110") + P("M490 200 L620 160 L620 70")
                   + P("M280 66 L280 176", "dr red") + P("M500 206 L626 166", "dr red") + P("M300 50 L430 10", "dr red")
                   + T(150, 130, "742 mm", 28) + T(560, 214, "345 mm", 28) + T(250, 30, "289 mm", 28, anchor="end")
                   + T(860, 120, "345 × 289 × 742", 34, anchor="end", weight=700) + T(860, 156, "mm · kotak runcit", 24, fill=MUTE, anchor="end", fam="Manrope", weight=500), 860, 220)
    if kind == "big":       # one big number + unit (count-up)
        return svg(CNT(0, 150, a["to"], a.get("fmt", ""), 150, dec=a.get("dec", 0)) + T(a.get("ux", 250), 150, a["unit"], 54, weight=300)
                   + P(f"M0 182 L{a.get('line', 520)} 182", "dr red"), 860, 200)
    if kind == "pair":      # two numbers side by side
        l, r = a["l"], a["r"]
        return svg(CNT(0, 120, l["to"], l.get("fmt", ""), 104, dec=l.get("dec", 0)) + T(l["ux"], 120, l["unit"], 40, weight=300)
                   + T(0, 172, l["lab"], 26, fill=MUTE, fam="Manrope", weight=500)
                   + P("M420 30 L420 180") + CNT(460, 120, r["to"], r.get("fmt", ""), 104, dec=r.get("dec", 0))
                   + T(r["ux"], 120, r["unit"], 40, weight=300) + T(460, 172, r["lab"], 26, fill=MUTE, fam="Manrope", weight=500), 860, 200)
    if kind == "list":      # what's in the box, ticked one by one
        rows = []
        for k, it in enumerate(a["items"]):
            x, y = (0 if k < 4 else 440), 34 + (k % 4) * 54
            rows.append(f'<g class="li">{P(f"M{x} {y - 8} L{x + 10} {y + 2} L{x + 28} {y - 18}", "dr red")}'
                        f'{T(x + 46, y + 2, html.escape(it), 29, fam="Manrope", weight=600)}</g>')
        return svg("".join(rows), 860, 230)
    if kind == "dock":      # dock outline with charge + air waves
        return svg(P("M120 170 L140 110 L380 110 L400 170 Z") + P("M230 110 L230 20 L290 20 L290 110") + P("M60 186 L460 186")
                   + P("M520 70 C560 40 600 100 640 70 C680 40 720 100 760 70", "dr red") + P("M520 130 C560 100 600 160 640 130 C680 100 720 160 760 130", "dr red")
                   + T(520, 190, "Cas + kering dalam satu dok", 26, fill=MUTE, fam="Manrope", weight=500), 860, 200)
    if kind == "tanks":     # clean / dirty tank, water level rises
        def tank(x, ml, lab, h):
            return (P(f"M{x} 20 L{x} 180 L{x + 120} 180 L{x + 120} 20") +
                    f'<rect class="lvl" x="{x + 6}" y="{180 - h}" width="108" height="{h - 6}" fill="{a.get("c" + str(x), RED)}" opacity=".85"/>'
                    + T(x + 150, 110, ml, 60, weight=700) + T(x + 150, 150, lab, 26, fill=MUTE, fam="Manrope", weight=500))
        return svg(tank(0, "870 ml", "air bersih", 140).replace(f'fill="{RED}"', 'fill="#9FC9E6"') + tank(440, "720 ml", "air kotor", 112).replace(f'fill="{RED}"', 'fill="#8B8478"'), 860, 200)
    if kind == "dial":      # rotating roller dial + number
        ticks = "".join(f'<line x1="100" y1="16" x2="100" y2="34" stroke="{INK}" stroke-width="3" transform="rotate({k * 30} 100 100)"/>' for k in range(12))
        return svg(f'<g class="spin" style="transform-origin:100px 100px">{ticks}<circle cx="100" cy="100" r="84" fill="none" stroke="{INK}" stroke-width="3"/>'
                   f'<line x1="100" y1="100" x2="100" y2="30" stroke="{RED}" stroke-width="5"/></g>'
                   + CNT(250, 120, a["to"], a.get("fmt", ""), 110) + T(a.get("ux", 520), 120, a["unit"], 44, weight=300)
                   + T(250, 172, a["lab"], 28, fill=MUTE, fam="Manrope", weight=500), 860, 200)
    if kind == "suction":   # rings pulling inwards
        rings = "".join(f'<circle class="ring" cx="100" cy="100" r="{r}" fill="none" stroke="{RED if k == 0 else INK}" stroke-width="3"/>'
                        for k, r in enumerate((30, 55, 80)))
        return svg(rings + CNT(250, 120, 20000, "comma", 110) + T(640, 120, "Pa", 48, weight=300)
                   + T(250, 172, "kuasa sedutan", 28, fill=MUTE, fam="Manrope", weight=500), 860, 200)
    if kind == "edge":      # wall + roller with the < 1 mm gap
        return svg(P("M40 10 L40 190 M40 190 L520 190") + '<rect class="slide" x="60" y="110" width="300" height="76" rx="14" fill="none" stroke="#141414" stroke-width="3"/>'
                   + P("M44 96 L56 96", "dr red") + T(64, 86, "&lt; 1 mm", 40, weight=700, fill=RED)
                   + T(580, 110, "Edge-to-Edge", 36, weight=700) + T(580, 150, "rapat ke dinding", 26, fill=MUTE, fam="Manrope", weight=500), 860, 200)
    if kind == "flat":      # handle swings from upright to flat 180° under a sofa line (12.5 cm)
        return svg(P("M20 186 L840 186") + P("M380 60 L840 60 L840 186", "dr") + T(600, 44, "perabot", 24, fill=MUTE, fam="Manrope", weight=500)
                   + '<g class="swing" style="transform-origin:120px 170px"><rect x="100" y="150" width="60" height="30" rx="8" fill="#141414"/>'
                   f'<line x1="130" y1="160" x2="130" y2="10" stroke="{INK}" stroke-width="8" stroke-linecap="round"/></g>'
                   + P("M820 70 L820 180", "dr red") + T(800, 132, "12.5 cm", 30, weight=700, fill=RED, anchor="end")
                   + T(420, 140, "180°", 72, weight=700), 860, 200)
    if kind == "swivel":    # 70° arc
        return svg(P("M200 180 L200 40") + P("M200 180 L331 70", "dr red") + P("M200 80 A100 100 0 0 1 277 116", "dr red")
                   + T(250, 60, "70°", 60, weight=700, fill=RED) + T(420, 110, "Swivel 70°", 40, weight=700)
                   + T(420, 150, "lincah keliling perabot", 26, fill=MUTE, fam="Manrope", weight=500), 860, 200)
    if kind == "battery":   # battery bar fills + area
        return svg('<rect x="0" y="40" width="300" height="120" rx="16" fill="none" stroke="#141414" stroke-width="4"/><rect x="304" y="80" width="14" height="40" rx="4" fill="#141414"/>'
                   + f'<rect class="bar" x="12" y="52" width="276" height="96" rx="8" fill="{RED}" style="transform-origin:12px 100px"/>'
                   + CNT(370, 120, 38, "", 104) + T(500, 120, "min", 40, weight=300) + T(370, 172, "mod Eco · hingga 284 m²", 28, fill=MUTE, fam="Manrope", weight=500), 860, 200)
    if kind == "step":      # wheel climbs a threshold
        return svg(P("M0 186 L330 186 L330 150 L840 150") + '<g class="roll"><circle cx="0" cy="0" r="30" fill="none" stroke="#141414" stroke-width="4"/>'
                   f'<line x1="0" y1="0" x2="0" y2="-30" stroke="{RED}" stroke-width="4"/></g>'
                   + T(420, 100, "Melepasi bendul", 36, weight=700) + T(420, 136, "Enhanced Obstacle Clearance", 24, fill=MUTE, fam="Manrope", weight=500), 860, 200)
    if kind == "wave":      # voice alert bars
        bars = "".join(f'<rect class="vb" x="{k * 26}" y="40" width="14" height="120" rx="7" fill="{RED if k % 3 == 1 else INK}" style="transform-origin:{k * 26 + 7}px 100px"/>' for k in range(10))
        return svg(bars + T(320, 100, "Voice Alert", 44, weight=700) + T(320, 140, "+ lampu penunjuk status", 26, fill=MUTE, fam="Manrope", weight=500), 860, 200)
    if kind == "heat":      # 90 °C + heat waves
        waves = "".join(P(f"M{420 + k * 60} 130 C{395 + k * 60} 108 {445 + k * 60} 86 {420 + k * 60} 64 C{395 + k * 60} 42 {445 + k * 60} 30 {420 + k * 60} 14", "dr red") for k in range(3))
        return svg(CNT(0, 150, 90, "", 150) + T(190, 150, "°C", 64, weight=300) + T(0, 192, a.get("lab", ""), 28, fill=MUTE, fam="Manrope", weight=500) + waves, 860, 210)
    if kind == "pct":       # ring fills to 99.99 %
        return svg(f'<circle cx="100" cy="100" r="80" fill="none" stroke="#D3D0C8" stroke-width="12"/>'
                   + P("M100 20 A80 80 0 1 1 99.9 20", "dr red", 'stroke-width="12"')
                   + CNT(230, 128, 99.99, "", 104, dec=2) + T(560, 128, "%", 52, weight=300)
                   + T(230, 176, "kadar pembuangan bakteria · TÜV", 26, fill=MUTE, fam="Manrope", weight=500), 860, 200)
    if kind == "warranty":
        return svg(f'<circle cx="100" cy="100" r="86" fill="none" stroke="{INK}" stroke-width="3"/>' + P("M100 14 A86 86 0 1 1 99.9 14", "dr red", 'stroke-width="6"')
                   + T(100, 132, "2", 96, weight=700, anchor="middle") + T(240, 90, "TAHUN", 44, weight=700)
                   + T(240, 130, "waranti rasmi tempatan", 28, fill=MUTE, fam="Manrope", weight=500)
                   + T(240, 170, "SIRIM · hantar dari Kuala Lumpur", 28, fill=MUTE, fam="Manrope", weight=500), 860, 200)
    if kind == "smart":     # three steps: clean -> dry -> store
        out = []
        for k, (n, lab) in enumerate((("01", "Cuci"), ("02", "Kering"), ("03", "Simpan"))):
            x = k * 290
            out.append(f'<g class="li">{T(x, 70, n, 30, fill=RED, fam="Michroma", weight=400)}{T(x, 130, lab, 52, weight=700)}{P(f"M{x} 160 L{x + 230} 160", "dr")}</g>')
        return svg("".join(out), 860, 200)
    return ""


def build(key):
    shots = SHOTS[key]
    P_ = D.parent / PROJ[key]
    sd = P_ / "assets/shots"; sd.mkdir(parents=True, exist_ok=True)
    # shot timeline: each shot starts XF before the previous one ends
    tl, t = {}, 0.0
    for sid, *_ in shots:
        src = D / f"shots/{sid}.mp4"
        if not (sd / f"{sid}.mp4").exists() or (sd / f"{sid}.mp4").stat().st_mtime < src.stat().st_mtime:
            shutil.copy(src, sd / f"{sid}.mp4")
        d = round(dur(src) - 0.02, 3)
        tl[sid] = (round(t, 3), d)
        t += d - XF
    TOTAL = round(t + XF, 3)
    beats = BEATS[key]
    pos = {b_sid: p for b in beats for b_sid, p in b.get("pos", {}).items()}
    # beat windows
    for b in beats:
        s0, s1 = b["shots"][0], b["shots"][-1]
        b["t0"] = tl[s0][0] + (XF if s0 != shots[0][0] else 0)
        b["t1"] = tl[s1][0] + tl[s1][1] - (0 if s1 == shots[-1][0] else XF)
    css = f"""
@font-face {{ font-family: "Michroma"; src: url(assets/fonts/Michroma.woff2) format("woff2"); }}
@font-face {{ font-family: "Sora"; src: url(assets/fonts/Sora-var.woff2) format("woff2"); font-weight: 100 800; }}
@font-face {{ font-family: "Manrope"; src: url(assets/fonts/Manrope-var.woff2) format("woff2"); font-weight: 200 800; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: {PAPER}; }}
#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: {PAPER}; }}
.grain {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 30%, rgba(255,255,255,.55), rgba(255,255,255,0) 70%); }}
#stage {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; background: #111; transform-origin: 0 0; }}
#cshadow {{ position: absolute; left: 56px; top: 118px; width: 968px; height: 872px; border-radius: 40px; box-shadow: 0 34px 70px rgba(20,20,20,.22); opacity: 0; }}
.sw {{ position: absolute; inset: 0; overflow: hidden; }}
.sw video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
#tshade {{ position: absolute; inset: 0; pointer-events: none; opacity: 0; background: linear-gradient(180deg, rgba(0,0,0,.62) 0%, rgba(0,0,0,.35) 30%, rgba(0,0,0,0) 52%); }}
#shade {{ position: absolute; inset: 0; pointer-events: none; opacity: 0;
  background: linear-gradient(180deg, rgba(0,0,0,.30) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 40%, rgba(0,0,0,.72) 62%, rgba(0,0,0,.55) 80%, rgba(0,0,0,.35) 100%); }}
#prog {{ position: absolute; left: 0; bottom: 0; height: 6px; width: 100%; background: {RED}; transform-origin: 0 50%; }}
.beat {{ position: absolute; left: 64px; width: 880px; opacity: 0; }}
.beat.full {{ top: 1040px; color: #fff; }}
.beat.card {{ top: 1024px; color: {INK}; }}
.beat.title {{ top: 250px; left: 0; width: 1080px; text-align: center; color: #fff; }}
.full .kick, .title .kick {{ text-shadow: 0 2px 14px rgba(0,0,0,.55); }}
.kick {{ display: flex; align-items: center; gap: 18px; font-family: "Michroma"; font-size: 24px; letter-spacing: 7px; margin-bottom: 18px; }}
.kick i {{ display: block; width: 46px; height: 4px; background: {RED}; transform-origin: 0 50%; }}
.title .kick {{ justify-content: center; }}
.hd {{ font-family: "Sora"; font-weight: 700; font-size: 70px; line-height: 1.1; letter-spacing: -1px; }}
.full .hd {{ font-size: 78px; font-weight: 700; text-shadow: 0 4px 30px rgba(0,0,0,.35); }}
.big {{ font-family: "Michroma"; font-size: 118px; line-height: 1.08; letter-spacing: 4px; text-shadow: 0 6px 40px rgba(0,0,0,.35); }}
.m {{ display: inline-block; overflow: hidden; vertical-align: bottom; padding-bottom: 6px; margin-bottom: -6px; }}
.w {{ display: inline-block; }}
.hot {{ color: {RED}; background: linear-gradient(currentColor, currentColor) no-repeat 0 96% / 0% 4px; }}
.title .hot {{ color: #FF3B30; background: none; }}
.full .hot {{ color: #fff; background: linear-gradient({RED}, {RED}) no-repeat 0 100% / 0% 100%; padding: 0 8px; margin: 0 -2px; }}
.sub {{ font-family: "Manrope"; font-weight: 600; font-size: 34px; line-height: 1.35; margin-top: 18px; color: {MUTE}; max-width: 860px; }}
.full .sub, .title .sub {{ color: rgba(255,255,255,.9); text-shadow: 0 2px 16px rgba(0,0,0,.4); }}
.title .sub {{ margin: 26px auto 0; }}
.dia {{ display: block; margin-top: 34px; overflow: visible; width: 952px; height: auto; }}
.dia path {{ fill: none; stroke: {INK}; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 1; stroke-dashoffset: 1; }}
.dia path.red {{ stroke: {RED}; stroke-width: 4; }}
.full .dia path {{ stroke: #fff; }}
"""
    body, js = [], []
    add = js.append
    add(f'tl.fromTo("#prog", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {TOTAL}, ease: "none" }}, 0);')
    for i, (sid, *_r) in enumerate(shots):
        t0, d = tl[sid]
        op = pos.get(sid, "50% 50%")
        body.append(f'<div class="sw" id="sw-{sid}"><video id="v-{sid}" class="clip" src="assets/shots/{sid}.mp4" muted playsinline '
                    f'data-start="{t0}" data-duration="{d}" data-media-start="0" data-track-index="{1 + i % 2}"></video></div>')
        if i:
            add(f'tl.fromTo("#sw-{sid}", {{ opacity: 0 }}, {{ opacity: 1, duration: {XF}, ease: "sine.inOut", immediateRender: false }}, {t0});')
        z0, z1 = (1.0, 1.06) if i % 2 == 0 else (1.06, 1.0)
        add(f'tl.fromTo("#v-{sid}", {{ scale: {z0} }}, {{ scale: {z1}, duration: {d}, ease: "none", immediateRender: false }}, {t0});')
    # stage morph FULL <-> CARD (transform + clip-path only, so it stays sub-pixel smooth)
    def st(b):
        return CARD(focus(b)) if b["mode"] == "card" else FULL()
    add(f'tl.set("#stage", {json.dumps(st(beats[0]))}, 0);')
    m0 = beats[0]["mode"] == "card"
    add(f'tl.fromTo("#shade", {{ opacity: 0 }}, {{ opacity: {0 if m0 else 1}, duration: 0.01 }}, 0);')
    add(f'tl.set("#cshadow", {{ opacity: {1 if m0 else 0} }}, 0);')
    prev = st(beats[0])
    for b in beats[1:]:
        cur = st(b)
        if cur != prev:
            card = b["mode"] == "card"
            add(f'tl.to("#stage", {json.dumps(dict(cur, duration=0.8, ease="expo.inOut"))}, {b["t0"] - 0.45:.3f});')
            add(f'tl.to("#shade", {{ opacity: {0 if card else 1}, duration: 0.6 }}, {b["t0"] - 0.4:.3f});')
            add(f'tl.to("#cshadow", {{ opacity: {1 if card else 0}, duration: 0.6 }}, {b["t0"] - (0.1 if card else 0.45):.3f});')
            prev = cur
    # beats
    for n, b in enumerate(beats):
        bid = f"b{n + 1:02d}"
        t0, t1 = b["t0"] + (0.35 if b["mode"] == "card" and n else 0.15), b["t1"] - 0.1
        parts = []
        if b.get("kick"):
            parts.append(f'<div class="kick"><i></i><span class="kt">{html.escape(b["kick"])}</span></div>')
        if b["mode"] == "title":
            parts.append(f'<div class="big">{"<br>".join(rich(l) for l in b["title"])}</div>')
        if b.get("hd"):
            parts.append(f'<div class="hd">{rich(b["hd"])}</div>')
        if b.get("sub"):
            parts.append(f'<div class="sub">{html.escape(b["sub"])}</div>')
        if b.get("dia"):
            parts.append(dia(b["dia"], b.get("a", {})))
        body.append(f'<div class="beat {b["mode"]}" id="{bid}">{"".join(parts)}</div>')
        S = f"#{bid}"
        anim = b.get("anim", "rise")
        add(f'tl.set("{S}", {{ opacity: 1 }}, {t0:.3f});')
        add(f'tl.fromTo("{S} .kick i", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, {t0:.3f});')
        add(f'tl.fromTo("{S} .kt", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.7, ease: "expo.out", immediateRender: false }}, {t0 + 0.1:.3f});')
        if anim == "zoom":      # title words zoom in out of a blur
            add(f'tl.fromTo("{S} .w", {{ scale: 1.6, opacity: 0, filter: "blur(18px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 1.0, ease: "expo.out", stagger: 0.12, immediateRender: false }}, {t0 + 0.15:.3f});')
        elif anim == "out":     # zoom out (small -> settle)
            add(f'tl.fromTo("{S} .w", {{ scale: 0.6, opacity: 0, filter: "blur(10px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.8, ease: "back.out(1.6)", stagger: 0.06, immediateRender: false }}, {t0 + 0.15:.3f});')
        elif anim == "slide":   # words slide in from the right
            add(f'tl.fromTo("{S} .w", {{ xPercent: 120, opacity: 0 }}, {{ xPercent: 0, opacity: 1, duration: 0.7, ease: "expo.out", stagger: 0.05, immediateRender: false }}, {t0 + 0.15:.3f});')
        else:                   # masked rise
            add(f'tl.fromTo("{S} .w", {{ yPercent: 115 }}, {{ yPercent: 0, duration: 0.75, ease: "expo.out", stagger: 0.05, immediateRender: false }}, {t0 + 0.15:.3f});')
        hs = "100%" if b["mode"] == "full" else "4px"
        add(f'tl.fromTo("{S} .hot", {{ backgroundSize: "0% {hs}" }}, {{ backgroundSize: "100% {hs}", duration: 0.5, ease: "power3.inOut", immediateRender: false }}, {t0 + 0.55:.3f});')
        if b["mode"] == "title":
            add(f'tl.fromTo("#tshade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5, immediateRender: false }}, {max(0, t0 - 0.3):.3f});')
            add(f'tl.to("#tshade", {{ opacity: 0, duration: 0.4 }}, {t1 - 0.2:.3f});')
        add(f'tl.fromTo("{S} .sub", {{ opacity: 0, y: 22 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: "power3.out", immediateRender: false }}, {t0 + 0.45:.3f});')
        if b.get("dia"):
            td = t0 + 0.55
            add(f'tl.fromTo("{S} .dia path", {{ strokeDashoffset: 1 }}, {{ strokeDashoffset: 0, duration: 1.1, ease: "power2.inOut", stagger: 0.12, immediateRender: false }}, {td:.3f});')
            add(f'tl.fromTo("{S} .dt", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out", stagger: 0.08, immediateRender: false }}, {td + 0.2:.3f});')
            add(f'tl.fromTo("{S} .li", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out", stagger: {b.get("a", {}).get("st", 0.45)}, immediateRender: false }}, {td:.3f});')
            add(f'tl.fromTo("{S} .lvl", {{ scaleY: 0, transformOrigin: "50% 100%" }}, {{ scaleY: 1, duration: 1.6, ease: "power2.inOut", immediateRender: false }}, {td + 0.3:.3f});')
            add(f'tl.fromTo("{S} .bar", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 1.8, ease: "power2.inOut", immediateRender: false }}, {td + 0.3:.3f});')
            add(f'tl.fromTo("{S} .spin", {{ rotation: 0 }}, {{ rotation: 720, duration: {t1 - td:.3f}, ease: "none", immediateRender: false }}, {td:.3f});')
            add(f'tl.fromTo("{S} .swing", {{ rotation: 0 }}, {{ rotation: 90, duration: 1.4, ease: "power3.inOut", immediateRender: false }}, {td + 0.5:.3f});')
            add(f'tl.fromTo("{S} .ring", {{ scale: 1.6, opacity: 0, transformOrigin: "100px 100px" }}, {{ scale: 1, opacity: 1, duration: 1.2, ease: "expo.out", stagger: 0.15, immediateRender: false }}, {td:.3f});')
            add(f'tl.fromTo("{S} .slide", {{ x: 300 }}, {{ x: 0, duration: 1.3, ease: "expo.out", immediateRender: false }}, {td:.3f});')
            add(f'tl.fromTo("{S} .roll", {{ x: 0, y: 156, rotation: 0 }}, {{ keyframes: [{{ x: 300, y: 156, rotation: 300, duration: 1.0 }}, {{ x: 360, y: 120, rotation: 380, duration: 0.4 }}, {{ x: 380, y: 120, rotation: 400, duration: 0.2 }}], ease: "power1.inOut", immediateRender: false }}, {td:.3f});')
            add(f'tl.fromTo("{S} .vb", {{ scaleY: 0.2 }}, {{ keyframes: [{{ scaleY: 1, duration: 0.25 }}, {{ scaleY: 0.4, duration: 0.25 }}, {{ scaleY: 0.85, duration: 0.25 }}, {{ scaleY: 0.3, duration: 0.25 }}, {{ scaleY: 0.7, duration: 0.25 }}], stagger: 0.07, immediateRender: false }}, {td:.3f});')
            add(f'document.querySelectorAll("{S} .cnt").forEach(function (el) {{ var o = {{ v: 0 }}, to = +el.dataset.to, dec = +el.dataset.dec, fmt = el.dataset.fmt;'
                f' tl.fromTo(o, {{ v: 0 }}, {{ v: to, duration: 1.4, ease: "expo.out", immediateRender: false, onUpdate: function () {{'
                f' var s = o.v.toFixed(dec); if (fmt === "comma") s = Math.round(o.v).toLocaleString("en-US"); el.textContent = s; }} }}, {td + 0.2:.3f}); }});')
        # exit
        add(f'tl.to("{S}", {{ opacity: 0, y: -18, filter: "blur(6px)", duration: 0.35, ease: "power2.in" }}, {t1 - 0.35:.3f});')
    page = f"""<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{TITLE[key]}</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>{css}</style>
  </head>
  <body>
    <!-- GENERATED by videos/_unbox/tools/rr.py (shots.py + beats.py) — edit those, not this file. -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-fps="60" data-width="1080" data-height="1920">
      <div class="grain"></div>
      <div id="cshadow"></div>
      <div id="stage">
        {chr(10).join("        " + x for x in body if x.startswith('<div class="sw"')).strip()}
        <div id="shade"></div>
        <div id="tshade"></div>
        <div id="prog"></div>
      </div>
      {chr(10).join("      " + x for x in body if x.startswith('<div class="beat')).strip()}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in js).strip()}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    (P_ / "index.html").write_text(page)
    (P_ / "data/timeline.json").write_text(json.dumps({"total": TOTAL, "shots": tl,
                                                       "beats": [{k: b[k] for k in ("t0", "t1", "mode")} | {"hd": b.get("hd") or " / ".join(b.get("title", []))} for b in beats]}, indent=1, ensure_ascii=False))
    print(PROJ[key], "total", TOTAL, "s,", len(shots), "shots,", len(beats), "beats")


if __name__ == "__main__":
    build(sys.argv[1])
