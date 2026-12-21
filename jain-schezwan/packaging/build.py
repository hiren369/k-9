"""Builds the Chaska brand + packaging concept files (SVG + HTML preview).
Run: python3 build.py  (from this folder). Outputs into this folder.
All sizes in millimetres. Dimensions are ASSUMED until the printer sends die-lines.
"""
from pathlib import Path

OUT = Path(__file__).parent

RED = "#D62718"
INK = "#1B1414"
CREAM = "#FBF1DE"
SAFFRON = "#F2A33A"
VEG = "#1E8E3E"

FONT_CSS = (
    "@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:"
    "opsz,wght@12..96,400;12..96,600;12..96,800&family=Inter:wght@400;600;700&family=Caveat:wght@600;700&display=swap');"
    ".w{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-0.04em}"
    ".h{font-family:'Bricolage Grotesque',sans-serif;font-weight:600}"
    ".b{font-family:Inter,sans-serif;font-weight:400}"
    ".bb{font-family:Inter,sans-serif;font-weight:700}"
    ".s{font-family:Caveat,cursive;font-weight:700}"
)


def chilli(x, y, s=1.0, body=RED, stem=VEG):
    """Small chilli icon; (x, y) top-left, s = scale (base ~10 x 6 mm)."""
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        f'<path d="M1.2,3.2 C2.5,0.8 6.5,0.2 9.4,2.2 C7.2,2.0 4.6,3.2 2.6,5.6 C1.8,6.4 0.6,5.6 1.2,3.2 Z" fill="{body}"/>'
        f'<path d="M8.6,1.9 C9.2,1.0 9.9,0.6 10.6,0.7 L10.4,1.4 C9.9,1.4 9.5,1.8 9.3,2.4 Z" fill="{stem}"/>'
        "</g>"
    )


def veg_mark(x, y, size=4.0):
    """FSSAI-style vegetarian symbol: green square outline with filled green circle."""
    r = size * 0.28
    return (
        f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#fff" stroke="{VEG}" stroke-width="{size*0.09}"/>'
        f'<circle cx="{x+size/2}" cy="{y+size/2}" r="{r}" fill="{VEG}"/>'
    )


def wordmark(x, y, size, fill=CREAM, anchor="middle", chilli_fill=SAFFRON):
    """'chaska' wordmark with a chilli accent over the 'k'. (x, y) is the text baseline."""
    w = size * 2.55  # approx rendered width of 'chaska' at this font size
    left = x - w / 2 if anchor == "middle" else x
    cx = left + w * 0.66
    return (
        f'<text x="{x}" y="{y}" class="w" font-size="{size}" fill="{fill}" text-anchor="{anchor}">chaska</text>'
        + chilli(cx, y - size * 0.98, size / 22, body=chilli_fill, stem=VEG)
    )


def svg(w, h, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">'
        f"<title>{title}</title><style>{FONT_CSS.replace('&', '&amp;')}</style>{body}</svg>"
    )


CLAIMS = "No onion · No garlic · No ginger · No vinegar"

MANDATORY = [
    "<tspan class='bb'>Ingredients:</tspan> [list in order, heaviest first — from recipe card]",
    "<tspan class='bb'>Allergens:</tspan> [e.g. Contains soy — if soy sauce used]",
    "<tspan class='bb'>Net Qty:</tspan> {qty} · <tspan class='bb'>MRP:</tspan> ₹___ (incl. of all taxes)",
    "<tspan class='bb'>Batch:</tspan> ____ · <tspan class='bb'>Mfd:</tspan> __/__/__ · <tspan class='bb'>Best before:</tspan> ___ (refrigerated)",
    "Keep refrigerated. Use a clean, dry spoon.",
    "<tspan class='bb'>Mfd by:</tspan> [Name], [Full address], Surat, Gujarat",
    "<tspan class='bb'>FSSAI Reg. No.:</tspan> ______________",
    "<tspan class='bb'>Customer care:</tspan> +91 _____ · hello@chaska.___",
]


def info_block(x, y, qty, fs=1.55, lh=2.25, width_note=False):
    lines = [l.format(qty=qty) for l in MANDATORY]
    out = [f'<text x="{x}" y="{y}" class="b" font-size="{fs}" fill="{INK}">']
    for i, l in enumerate(lines):
        out.append(f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{l}</tspan>')
    out.append("</text>")
    return "".join(out)


# ---------- 1. 50 g tub LID label (round, 60 mm) ----------
def lid():
    d = 60
    c = d / 2
    body = [
        f'<circle cx="{c}" cy="{c}" r="{c}" fill="{RED}"/>',
        f'<circle cx="{c}" cy="{c}" r="{c-2.2}" fill="none" stroke="{CREAM}" stroke-width="0.35" stroke-dasharray="0.8 0.8" opacity="0.7"/>',
        f'<rect x="{c-7}" y="13.5" width="14" height="4.6" rx="2.3" fill="none" stroke="{CREAM}" stroke-width="0.4"/>',
        f'<text x="{c}" y="16.9" class="bb" font-size="2.6" fill="{CREAM}" text-anchor="middle" letter-spacing="0.4">JAIN</text>',
        wordmark(c, 33, 13),
        f'<text x="{c}" y="40.5" class="h" font-size="4" fill="{CREAM}" text-anchor="middle">Schezwan Chutney</text>',
        f'<path id="arc" d="M {c-24.5},{c+6} A 25 25 0 0 0 {c+24.5},{c+6}" fill="none"/>',
        f'<text class="bb" font-size="2.0" fill="{SAFFRON}" letter-spacing="0.1"><textPath href="#arc" startOffset="50%" text-anchor="middle">{CLAIMS.upper()}</textPath></text>',
        veg_mark(c - 2, 6.2, 4),
    ]
    return svg(d, d, "".join(body), "Chaska 50 g tub lid label (60 mm round)")


# ---------- 2. 50 g tub SIDE WRAP label (190 x 32 mm) ----------
def wrap():
    w, h = 190, 32
    a, b = 62, 62  # panel widths; panel C = rest
    body = [
        f'<rect width="{w}" height="{h}" fill="{CREAM}"/>',
        # Panel A: front
        f'<rect width="{a}" height="{h}" fill="{RED}"/>',
        wordmark(a / 2, 17, 11),
        f'<text x="{a/2}" y="23.5" class="h" font-size="3.6" fill="{CREAM}" text-anchor="middle">Jain Schezwan Chutney</text>',
        f'<text x="{a/2}" y="28.6" class="bb" font-size="2.2" fill="{SAFFRON}" text-anchor="middle" letter-spacing="0.3">NET QTY 50 g</text>',
        veg_mark(3, 3, 4),
        # Panel B: story + claims
        f'<text x="{a+b/2}" y="9" class="h" font-size="3.6" fill="{RED}" text-anchor="middle">Ek baar chaska lag gaya,</text>',
        f'<text x="{a+b/2}" y="13.4" class="h" font-size="3.6" fill="{RED}" text-anchor="middle">toh lag gaya.</text>',
    ]
    labels = ["No Onion", "No Garlic", "No Ginger", "No Vinegar"]
    for i, t in enumerate(labels):
        cx = a + 8.5 + i * 15
        body.append(f'<circle cx="{cx}" cy="19" r="3.4" fill="none" stroke="{RED}" stroke-width="0.45"/>')
        body.append(f'<line x1="{cx-2.5}" y1="21.4" x2="{cx+2.4}" y2="16.6" stroke="{RED}" stroke-width="0.45"/>')
        body.append(f'<text x="{cx}" y="25.4" class="bb" font-size="1.8" fill="{INK}" text-anchor="middle">{t}</text>')
    body.append(f'<text x="{a+b/2}" y="31" class="s" font-size="3.6" fill="{RED}" text-anchor="middle">made with love by Shruti, Surat ♥</text>')
    # Panel C: mandatory info
    body.append(f'<line x1="{a+b}" y1="3" x2="{a+b}" y2="{h-3}" stroke="{RED}" stroke-width="0.25" stroke-dasharray="0.8 0.8"/>')
    body.append(info_block(a + b + 3, 6, "50 g"))
    body.append(f'<rect x="{w-22}" y="{h-9}" width="19" height="6" fill="#fff" stroke="{INK}" stroke-width="0.2"/>')
    body.append(f'<text x="{w-12.5}" y="{h-5.4}" class="b" font-size="1.4" fill="{INK}" text-anchor="middle">Batch / date stamp</text>')
    return svg(w, h, "".join(body), "Chaska 50 g tub side wrap (190 x 32 mm)")


# ---------- 3. SACHET front + back (70 x 100 mm each, shown side by side) ----------
def sachet():
    w, h = 70, 100
    seal = 6
    front = [
        f'<rect width="{w}" height="{h}" fill="{CREAM}"/>',
        f'<rect width="{w}" height="62" fill="{RED}"/>',
        f'<rect width="{w}" height="{seal}" fill="{INK}" opacity="0.12"/>',
        f'<rect y="{h-seal}" width="{w}" height="{seal}" fill="{INK}" opacity="0.12"/>',
        f'<path d="M0,{seal+3} l3,1.5 l-3,1.5 Z" fill="{CREAM}"/>',
        f'<text x="5" y="{seal+5}" class="b" font-size="1.6" fill="{CREAM}">tear here</text>',
        veg_mark(w - 9, seal + 3, 5),
        f'<rect x="{w/2-8}" y="17" width="16" height="5.2" rx="2.6" fill="none" stroke="{CREAM}" stroke-width="0.45"/>',
        f'<text x="{w/2}" y="20.8" class="bb" font-size="2.9" fill="{CREAM}" text-anchor="middle" letter-spacing="0.5">JAIN</text>',
        wordmark(w / 2, 40, 17),
        f'<text x="{w/2}" y="49" class="h" font-size="5" fill="{CREAM}" text-anchor="middle">Schezwan Chutney</text>',
        f'<text x="{w/2}" y="56" class="bb" font-size="2.2" fill="{SAFFRON}" text-anchor="middle" letter-spacing="0.2">{CLAIMS.upper()}</text>',
        f'<text x="{w/2}" y="73" class="h" font-size="3.6" fill="{RED}" text-anchor="middle">Ek baar chaska lag gaya,</text>',
        f'<text x="{w/2}" y="77.6" class="h" font-size="3.6" fill="{RED}" text-anchor="middle">toh lag gaya.</text>',
        f'<text x="{w/2}" y="87" class="bb" font-size="3" fill="{INK}" text-anchor="middle">NET QTY 10 g</text>',
    ]
    back = [
        f'<rect width="{w}" height="{h}" fill="{CREAM}"/>',
        f'<rect width="{w}" height="{seal}" fill="{INK}" opacity="0.12"/>',
        f'<rect y="{h-seal}" width="{w}" height="{seal}" fill="{INK}" opacity="0.12"/>',
        wordmark(6, 18, 8, fill=RED, anchor="start", chilli_fill=RED),
        f'<text x="{w-6}" y="21.5" class="s" font-size="3.4" fill="{INK}" text-anchor="end">small batches, big chaska</text>',
        f'<text x="6" y="27" class="h" font-size="3.4" fill="{INK}">3 ways to get the chaska</text>',
    ]
    ways = ["1  Jain fried rice / noodles: 1 sachet per plate", "2  Sandwich or frankie: spread before toasting", "3  Surti twist: on locho, khaman, khakhra"]
    for i, t in enumerate(ways):
        back.append(f'<text x="6" y="{33 + i*4.4}" class="b" font-size="2.3" fill="{INK}">{t}</text>')
    back.append(f'<text x="6" y="47" class="s" font-size="3.4" fill="{RED}">Hope you love it as much as my family does. — Shruti</text>')
    back.append(f'<line x1="6" y1="49.5" x2="{w-6}" y2="49.5" stroke="{RED}" stroke-width="0.3"/>')
    back.append(info_block(6, 54, "10 g", fs=1.75, lh=2.6))
    back.append(f'<rect x="{w-26}" y="{h-17}" width="20" height="8" fill="#fff" stroke="{INK}" stroke-width="0.2"/>')
    back.append(f'<text x="{w-16}" y="{h-12.4}" class="b" font-size="1.5" fill="{INK}" text-anchor="middle">Batch / date stamp</text>')
    gap = 8
    body = (
        "".join(front)
        + f'<g transform="translate({w+gap},0)">' + "".join(back) + "</g>"
    )
    return svg(w * 2 + gap, h, body, "Chaska 10 g sachet front and back (70 x 100 mm each)")


# ---------- 4. FESTIVE GIFT BOX front face (200 x 90 mm; holds 3 x 50 g tubs) ----------
def gift_box():
    w, h = 200, 90
    body = [f'<rect width="{w}" height="{h}" fill="{CREAM}"/>']
    # chilli pattern
    for row in range(5):
        for col in range(14):
            x = col * 15 + (7 if row % 2 else 0) - 4
            y = row * 18 + 4
            body.append(chilli(x, y, 0.9, body=RED, stem=VEG).replace("<g ", '<g opacity="0.10" ', 1))
    body += [
        f'<rect x="0" y="22" width="{w}" height="46" fill="{RED}"/>',
        wordmark(w / 2, 52, 26),
        f'<text x="{w/2}" y="63" class="h" font-size="5" fill="{CREAM}" text-anchor="middle">The Jain Schezwan Festive Box</text>',
        f'<text x="{w/2}" y="78" class="bb" font-size="3.2" fill="{INK}" text-anchor="middle" letter-spacing="0.4">MILD · CLASSIC · EXTRA HOT  ·  3 × 50 g</text>',
        f'<text x="{w/2}" y="84" class="b" font-size="2.4" fill="{INK}" text-anchor="middle">{CLAIMS}</text>',
        veg_mark(6, 6, 6),
    ]
    return svg(w, h, "".join(body), "Chaska festive gift box front (200 x 90 mm)")


# ---------- 4b. NOTE CARD from Shruti (90 x 55 mm, front + back) ----------
def note_card():
    w, h = 90, 55
    gap = 6
    front = [
        f'<rect width="{w}" height="{h}" rx="3" fill="{CREAM}"/>',
        f'<rect width="{w}" height="4" fill="{RED}"/>',
        f'<text x="7" y="13" class="s" font-size="5.2" fill="{RED}">Hi, I\'m Shruti!</text>',
    ]
    note = ["I make every batch of Chaska myself, in small",
            "batches in Surat. No onion, no garlic, no ginger,",
            "no vinegar. Just the way I make it for my family.",
            "Please tell me honestly how you liked it 🙏"]
    for i, t in enumerate(note):
        front.append(f'<text x="7" y="{21 + i*5}" class="s" font-size="3.6" fill="{INK}">{t}</text>')
    front.append(f'<text x="{w-7}" y="{h-7}" class="s" font-size="4.6" fill="{RED}" text-anchor="end">— Shruti</text>')
    front.append(wordmark(7, h - 6, 6, fill=RED, anchor="start", chilli_fill=RED))
    back = [
        f'<rect width="{w}" height="{h}" rx="3" fill="{RED}"/>',
        f'<text x="7" y="11" class="h" font-size="4" fill="{CREAM}">3 ways to get the chaska</text>',
    ]
    ways = ["1  Jain fried rice / noodles", "2  Sandwich or frankie", "3  On locho, khaman, khakhra"]
    for i, t in enumerate(ways):
        back.append(f'<text x="7" y="{19 + i*5}" class="b" font-size="3" fill="{CREAM}">{t}</text>')
    back.append(f'<rect x="{w-29}" y="{h-30}" width="22" height="22" fill="{CREAM}"/>')
    back.append(f'<text x="{w-18}" y="{h-18.5}" class="b" font-size="2.2" fill="{INK}" text-anchor="middle">WhatsApp</text>')
    back.append(f'<text x="{w-18}" y="{h-15.5}" class="b" font-size="2.2" fill="{INK}" text-anchor="middle">QR code</text>')
    back.append(f'<text x="7" y="{h-14}" class="bb" font-size="2.8" fill="{SAFFRON}">Scan to order &amp; share feedback</text>')
    back.append(f'<text x="7" y="{h-9}" class="b" font-size="2.6" fill="{CREAM}">+91 _____ _____</text>')
    body = "".join(front) + f'<g transform="translate({w+gap},0)">' + "".join(back) + "</g>"
    return svg(w * 2 + gap, h, body, "Note card from Shruti (90 x 55 mm, front and back)")


# ---------- 5. Logo ----------
def logo():
    w, h = 120, 50
    body = f'<rect width="{w}" height="{h}" rx="6" fill="{RED}"/>' + wordmark(w / 2, 33, 22)
    return svg(w, h, body, "Chaska wordmark")


FILES = {
    "chaska-logo.svg": logo,
    "chaska-50g-tub-lid.svg": lid,
    "chaska-50g-tub-wrap.svg": wrap,
    "chaska-10g-sachet.svg": sachet,
    "chaska-gift-box-front.svg": gift_box,
    "chaska-note-card-shruti.svg": note_card,
}


def html():
    swatches = [("Chilli Red", RED, "Main brand colour"), ("Ink", INK, "Text"), ("Cream", CREAM, "Background"),
                ("Saffron", SAFFRON, "Accent"), ("Veg Green", VEG, "Veg mark only")]
    sw = "".join(
        f'<div class="sw"><div class="chip" style="background:{c}"></div><b>{n}</b><span>{c}</span><small>{u}</small></div>'
        for n, c, u in swatches
    )
    range_rows = [("Schezwan", RED, "Launch product"), ("Green Chutney", "#2E7D32", "Future"),
                  ("Chilli Oil", "#7A1E1E", "Future"), ("Khajur Imli", "#7B4A1E", "Future")]
    rng = "".join(
        f'<div class="rng"><div class="band" style="background:{c}">chaska</div><b>{n}</b><small>{u}</small></div>'
        for n, c, u in range_rows
    )
    blocks = "".join(
        f'<section><h3>{fn.replace(".svg","").replace("chaska-","").replace("-"," ").title()}</h3><div class="art">{f()}</div></section>'
        for fn, f in FILES.items()
    )
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Chaska: Brand & Packaging Concepts</title>
<style>{FONT_CSS}
body{{margin:0;background:#f4efe6;color:{INK};font-family:Inter,sans-serif}}
header{{background:{RED};color:{CREAM};padding:40px 48px}}
header h1{{font-family:'Bricolage Grotesque';font-weight:800;font-size:64px;margin:0;letter-spacing:-0.04em}}
header p{{margin:6px 0 0;font-size:18px;opacity:.9}}
main{{max-width:1100px;margin:0 auto;padding:32px 24px 80px}}
h2{{font-family:'Bricolage Grotesque';font-size:28px;margin:40px 0 12px}}
h3{{font-family:'Bricolage Grotesque';font-size:20px;margin:0 0 12px}}
section{{background:#fff;border-radius:14px;padding:24px;margin:16px 0;box-shadow:0 1px 3px rgba(0,0,0,.06)}}
.art svg{{width:100%;height:auto;max-height:520px}}
.row{{display:flex;gap:16px;flex-wrap:wrap}}
.sw{{background:#fff;border-radius:12px;padding:12px;width:180px;display:flex;flex-direction:column;gap:2px}}
.chip{{height:70px;border-radius:8px;margin-bottom:8px;border:1px solid #0001}}
.sw span,.sw small,.rng small{{color:#666;font-size:13px}}
.rng{{background:#fff;border-radius:12px;padding:12px;width:220px}}
.band{{color:{CREAM};font-family:'Bricolage Grotesque';font-weight:800;font-size:30px;letter-spacing:-0.04em;border-radius:8px;padding:12px 16px;margin-bottom:8px}}
table{{border-collapse:collapse;width:100%;background:#fff;border-radius:12px;overflow:hidden}}
td,th{{padding:10px 14px;border-bottom:1px solid #eee;text-align:left;font-size:15px}}
th{{background:{CREAM}}}
.note{{background:{CREAM};border-left:4px solid {RED};padding:14px 18px;border-radius:8px;font-size:15px}}
</style></head><body>
<header><h1>chaska</h1><p>Jain Schezwan Chutney · Brand & packaging concepts v1 · for founders' review</p></header>
<main>
<h2>Pack sizes</h2>
<table><tr><th>Pack</th><th>Size</th><th>Use</th><th>When</th></tr>
<tr><td>Mini tub</td><td>30–40 g</td><td>Free samples ("Taste &amp; Tell")</td><td>Now</td></tr>
<tr><td><b>Tub</b></td><td><b>50 g</b></td><td>Main retail pack, fresh, refrigerated</td><td>Now</td></tr>
<tr><td>Family tub</td><td>100 g</td><td>Repeat buyers</td><td>After reorders are proven</td></tr>
<tr><td>Festive gift box</td><td>3 × 50 g (Mild · Classic · Extra Hot)</td><td>Diwali, Paryushan, wedding gifting</td><td>Festive season</td></tr>
<tr><td>Sachet</td><td>10 g</td><td>Stalls, caterers, tiffins, kirana counters</td><td>Only after lab-validated shelf life</td></tr>
<tr><td>Bulk tub</td><td>1 kg</td><td>Caterers, Jain Chinese stalls</td><td>After first business orders</td></tr>
</table>
<h2>Colours</h2><div class="row">{sw}</div>
<h2>Type</h2><section><div style="font-family:'Bricolage Grotesque';font-weight:800;font-size:44px;letter-spacing:-0.04em">Bricolage Grotesque: brand &amp; headlines</div>
<div style="font-family:Inter;font-size:20px;margin-top:8px">Inter: ingredients, information, body text</div>
<p style="color:#666">Both are free Google Fonts, so any printer or designer can download them.</p></section>
<h2>Range system: one brand, one colour per product</h2><div class="row">{rng}</div>
<h2>Pack designs</h2>{blocks}
<div class="note"><b>Before printing:</b> (1) get the exact die-line (template) from the tub, sachet and box suppliers. Sizes here are assumed; (2) fill all [brackets] with real details; (3) check label rules (minimum font size, nutrition table after lab test) with an FSSAI consultant; (4) print a small first batch.</div>
</main></body></html>"""


if __name__ == "__main__":
    for fn, f in FILES.items():
        (OUT / fn).write_text(f(), encoding="utf-8")
    (OUT / "chaska-brand-and-packaging.html").write_text(html(), encoding="utf-8")
    print("built", len(FILES) + 1, "files")
