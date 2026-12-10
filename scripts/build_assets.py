"""Generate the SVG panels used by README.md.

GitHub strips CSS from READMEs, so every designed section of the profile is an
SVG drawn here. Edit the content below and run:

    python3 scripts/build_assets.py
"""
import base64
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

FONT = "'Inter','Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"
BG = "#0A0812"
PANEL = "#120E1D"
CARD = "#16112A"
LINE = "#2A2142"
WHITE = "#F5F3FF"
MUTED = "#A9A3BD"
DIM = "#6F6888"
P1 = "#A78BFA"  # light purple
P2 = "#8B5CF6"  # purple
P3 = "#7C3AED"  # deep purple

# ----------------------------------------------------------------- primitives


def svg(w, h, body, extra_defs="", style=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">
<defs>
  <linearGradient id="btn" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9F67FF"/><stop offset="1" stop-color="{P3}"/></linearGradient>
  <linearGradient id="txt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C4B5FD"/><stop offset=".55" stop-color="{P2}"/><stop offset="1" stop-color="#E879F9"/></linearGradient>
  <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3B2D66"/><stop offset=".5" stop-color="{LINE}"/><stop offset="1" stop-color="#1B1530"/></linearGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
  {extra_defs}
</defs>
<style>
  .pulse {{ animation: pulse 2.4s ease-in-out infinite; }}
  @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .35; }} }}
  .spin {{ transform-origin: center; transform-box: fill-box; animation: spin 40s linear infinite; }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  .float {{ animation: float 6s ease-in-out infinite; }}
  @keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-6px); }} }}
  .draw {{ stroke-dasharray: 400; stroke-dashoffset: 400; animation: draw 2.5s ease-out forwards; }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
  {style}
</style>
{body}
</svg>
"""


def text(x, y, s, size=14, fill=WHITE, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{s}</text>')


ICONS = {
    "arrow": ["M5 12h14", "M13 6l6 6-6 6"],
    "arrow-up": ["M7 17 17 7", "M8 7h9v9"],
    "sparkle": ["M12 2l2.3 6.7L21 11l-6.7 2.3L12 20l-2.3-6.7L3 11l6.7-2.3z", "M19 2v4", "M17 4h4"],
    "monitor": ["M4 4h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z", "M8 21h8", "M12 17v4"],
    "layers": ["M12 2 2 7l10 5 10-5-10-5z", "M2 17l10 5 10-5", "M2 12l10 5 10-5"],
    "db": ["M3 5c0-1.7 4-3 9-3s9 1.3 9 3-4 3-9 3-9-1.3-9-3z", "M3 5v14c0 1.7 4 3 9 3s9-1.3 9-3V5", "M3 12c0 1.7 4 3 9 3s9-1.3 9-3"],
    "calendar": ["M5 4h14a2 2 0 0 1 2 2v13a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z", "M16 2v4", "M8 2v4", "M3 10h18"],
    "trophy": ["M8 21h8", "M12 17v4", "M7 4h10v5a5 5 0 0 1-10 0V4z", "M17 5h3v2a3 3 0 0 1-3 3", "M7 5H4v2a3 3 0 0 0 3 3"],
    "send": ["M22 2 11 13", "M22 2l-7 20-4-9-9-4z"],
    "code": ["M16 18l6-6-6-6", "M8 6l-6 6 6 6"],
    "external": ["M14 4h6v6", "M20 4l-9 9", "M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"],
    "test": ["M9 2h6", "M10 2v6l-5 9a3 3 0 0 0 2.6 5h8.8a3 3 0 0 0 2.6-5l-5-9V2", "M7 15h10"],
}


def icon(name, x, y, size=24, color=WHITE, sw=1.8):
    s = size / 24
    paths = "".join(f'<path d="{d}"/>' for d in ICONS[name])
    return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{color}" '
            f'stroke-width="{sw / s:.2f}" stroke-linecap="round" stroke-linejoin="round">{paths}</g>')


def arrow_dot(cx, cy, r=14, fill=P2, color=WHITE, kind="arrow"):
    size = r * 1.05
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>'
            + icon(kind, cx - size / 2, cy - size / 2, size, color, 2))


def pill_button(x, y, w, h, label, primary=True, size=14):
    if primary:
        bg = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="url(#btn)" filter="url(#glow)" opacity=".55"/>' \
             f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="url(#btn)"/>'
    else:
        bg = f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="{h / 2}" fill="none" stroke="#5B5375"/>'
    tw = w - 30
    return (bg + text(x + tw / 2 + 8, y + h / 2 + size * .36, label, size, WHITE, 600, "middle")
            + icon("arrow", x + w - 30, y + h / 2 - 7, 14, WHITE, 2))


def panel(w, h, rx=22):
    return (f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" fill="{BG}" stroke="{LINE}"/>')


def eyebrow(x, y, s):
    return text(x, y, s, 12, P1, 700, extra='letter-spacing="2.4"')


# ----------------------------------------------------------------- hero


def hero():
    W, H = 1000, 700
    b = [panel(W, H)]
    # ambient glow behind the portrait ring
    b.append('<circle cx="770" cy="330" r="230" fill="#6D28D9" opacity=".35" filter="url(#soft)"/>')
    b.append('<circle cx="770" cy="330" r="150" fill="#A855F7" opacity=".18" filter="url(#soft)"/>')

    # --- nav
    b.append('<rect x="36" y="22" width="40" height="40" rx="11" fill="url(#btn)"/>')
    b.append(text(56, 49, "AP", 17, WHITE, 800, "middle", 'letter-spacing="-.5"'))
    b.append(text(88, 39, "Asmi Pulgam", 16, WHITE, 700))
    b.append(text(88, 56, "AI/ML &amp; Software Engineer", 11.5, MUTED))
    b.append(pill_button(790, 24, 176, 38, "Let's Work Together", True, 13))
    b.append(f'<line x1="36" y1="84" x2="964" y2="84" stroke="{LINE}"/>')

    # --- left column
    b.append(f'<rect x="40" y="112" width="218" height="30" rx="15" fill="#17122A" stroke="{LINE}"/>')
    b.append('<circle cx="58" cy="127" r="7" fill="#22C55E" opacity=".25" class="pulse"/>')
    b.append('<circle cx="58" cy="127" r="4" fill="#22C55E"/>')
    b.append(text(72, 131.5, "Open to AI/ML &amp; SWE roles", 12.5, "#DCD7EE", 600))

    b.append(text(40, 205, "Building Intelligent", 46, WHITE, 800, extra='letter-spacing="-1.2"'))
    b.append(text(40, 260, "Systems That", 46, WHITE, 800, extra='letter-spacing="-1.2"'))
    b.append(text(40, 318, "Drive Results", 50, "url(#txt)", 800,
                  extra='font-style="italic" letter-spacing="-1.2"'))

    sub = ["I'm an M.S. Computer Science student at ASU who builds",
           "AI agents, RAG pipelines and full-stack products that are",
           "secure, tested and ready for production."]
    for i, s in enumerate(sub):
        b.append(text(40, 360 + i * 22, s, 15, MUTED))

    b.append(pill_button(40, 440, 136, 44, "Hire Me", True, 15))
    # outlined "View Work" button with play glyph
    b.append('<rect x="192.5" y="440.5" width="157" height="43" rx="21.5" fill="none" stroke="#5B5375"/>')
    b.append(f'<circle cx="216" cy="462" r="10" fill="none" stroke="{WHITE}" stroke-width="1.6"/>')
    b.append(f'<path d="M213 457.5v9l7-4.5z" fill="{WHITE}"/>')
    b.append(text(236, 467, "View My Work", 14, WHITE, 600))

    stats = [("calendar", "1.5+", "Years at Infosys", 40),
             ("layers", "6+", "Projects Shipped", 190),
             ("trophy", "4.00", "GPA at ASU", 340)]
    for ic, num, lab, x in stats:
        b.append(icon(ic, x, 530, 26, P1, 1.7))
        b.append(text(x + 38, 551, num, 26, WHITE, 800))
        b.append(text(x + 38, 571, lab, 11.5, MUTED))

    # --- right: ring with a cartoon gamer girl
    b.append('<circle cx="770" cy="330" r="205" fill="url(#room)"/>')
    avatar = base64.b64encode((OUT / "avatar.jpg").read_bytes()).decode()
    b.append('<g clip-path="url(#portrait)">')
    b.append(f'<image href="data:image/jpeg;base64,{avatar}" x="565" y="125" width="410" height="410" '
             'preserveAspectRatio="xMidYMid slice"/>')
    b.append('</g>')
    b.append('<circle cx="770" cy="330" r="205" fill="none" stroke="url(#ring)" stroke-width="2.5" filter="url(#glow)"/>')
    b.append(f'<circle cx="770" cy="330" r="222" fill="none" stroke="{P2}" stroke-opacity=".35" '
             'stroke-dasharray="2 10" class="spin"/>')

    # floating card: Build / Train / Deploy
    b.append('<g class="float">')
    b.append(f'<rect x="530" y="150" width="150" height="78" rx="14" fill="#1A1430" fill-opacity=".92" stroke="#3E3266"/>')
    b.append(icon("code", 544, 166, 20, P1, 2))
    for i, w in enumerate(["Build", "Train", "Deploy"]):
        b.append(text(574, 172 + i * 17, w, 12.5, WHITE, 600))
    b.append(arrow_dot(652, 190, 12))
    b.append('</g>')
    # floating chip: tests
    b.append('<g class="float" style="animation-delay:-3s">')
    b.append('<rect x="872" y="478" width="112" height="50" rx="14" fill="#1A1430" fill-opacity=".92" stroke="#3E3266"/>')
    b.append(icon("test", 884, 491, 22, "#4ADE80", 1.8))
    b.append(text(912, 500, "261 tests", 13, WHITE, 700))
    b.append(text(912, 516, "CI passing", 11, MUTED))
    b.append('</g>')

    # --- built-with strip
    b.append(f'<line x1="36" y1="606" x2="964" y2="606" stroke="{LINE}"/>')
    b.append(text(40, 643, "Built with", 13, MUTED, 600))
    b.append(text(40, 661, "industry tools", 13, MUTED, 600))
    b.append(f'<line x1="160" y1="630" x2="160" y2="670" stroke="{LINE}"/>')
    tools = ["Python", "PyTorch", "LangChain", "Azure", "AWS", "Docker", "React"]
    x = 190
    for t in tools:
        b.append(f'<rect x="{x}" y="640" width="9" height="9" rx="2" fill="{P1}" transform="rotate(45 {x + 4.5} 644.5)"/>')
        b.append(text(x + 18, 652, t, 17, "#E4E0F2", 700, extra='letter-spacing="-.3"'))
        x += 18 + len(t) * 10.4 + 30

    ring = ('<linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="#C4B5FD"/><stop offset=".5" stop-color="{P3}"/>'
            '<stop offset="1" stop-color="#E879F9"/></linearGradient>'
            '<clipPath id="portrait"><circle cx="770" cy="330" r="205"/></clipPath>'
            '<radialGradient id="room" cx=".72" cy=".25" r=".9">'
            '<stop offset="0" stop-color="#3B1A70"/><stop offset=".6" stop-color="#140D26"/>'
            '<stop offset="1" stop-color="#0A0714"/></radialGradient>')
    return svg(W, H, "\n".join(b), ring)


# ----------------------------------------------------------------- about


def about():
    W, H = 1000, 360
    b = [panel(W, H)]
    b.append(eyebrow(40, 50, "ABOUT ME"))
    b.append(text(40, 90, "An Engineer Who", 30, WHITE, 800, extra='letter-spacing="-.6"'))
    b.append(text(40, 126, "Ships Intelligent Tools", 30, WHITE, 800, extra='letter-spacing="-.6"'))
    para = ["I blend machine learning, backend engineering and",
            "product thinking to build AI tools people can trust:",
            "grounded in real data, secure, and well tested."]
    for i, s in enumerate(para):
        b.append(text(40, 160 + i * 20, s, 13.5, MUTED))
    checks = ["AI Agents, RAG &amp; LLM Fine-Tuning",
              "Secure, Scalable Backend Systems",
              "1.5+ Years Shipping at Infosys Finacle"]
    for i, s in enumerate(checks):
        y = 236 + i * 26
        b.append(f'<circle cx="49" cy="{y - 4}" r="8" fill="{P2}"/>')
        b.append(f'<path d="M45 {y - 4}l3 3 5-6" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
        b.append(text(66, y + 1, s, 13.5, "#DCD7EE", 500))
    b.append('<rect x="40.5" y="312.5" width="150" height="33" rx="16.5" fill="none" stroke="#5B5375"/>')
    b.append(text(58, 334, "More About Me", 13, WHITE, 600))
    b.append(icon("arrow", 160, 322, 14, WHITE, 2))

    # middle: workspace illustration in a notched frame
    x0, y0, w, h = 400, 34, 290, 292
    clip = (f'<clipPath id="frame"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="26"/></clipPath>'
            '<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1F4A"/>'
            '<stop offset="1" stop-color="#140F24"/></linearGradient>'
            '<linearGradient id="wave" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C084FC"/>'
            f'<stop offset="1" stop-color="{P3}"/></linearGradient>')
    b.append('<g clip-path="url(#frame)">')
    b.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="url(#wall)"/>')
    b.append('<circle cx="620" cy="120" r="80" fill="#A855F7" opacity=".35" filter="url(#soft)"/>')
    # window light bars
    for i in range(4):
        b.append(f'<rect x="{612 + i * 18}" y="44" width="10" height="120" fill="#C4B5FD" opacity=".07"/>')
    # monitor
    b.append('<rect x="446" y="98" width="200" height="126" rx="8" fill="#0D0A18" stroke="#4C3D7A"/>')
    b.append('<rect x="454" y="106" width="184" height="110" rx="4" fill="#1B1236"/>')
    b.append('<path d="M454 186c40-50 80 10 120-30s50-40 64-36v96H454z" fill="url(#wave)" opacity=".85"/>')
    b.append('<path d="M454 200c40-40 90 0 130-26s40-20 54-18v60H454z" fill="#6D28D9" opacity=".7"/>')
    b.append('<rect x="536" y="224" width="20" height="26" fill="#2B2345"/>')
    b.append('<rect x="512" y="248" width="68" height="6" rx="3" fill="#2B2345"/>')
    # desk + props
    b.append(f'<rect x="{x0}" y="254" width="{w}" height="80" fill="#1A1430"/>')
    b.append('<rect x="400" y="254" width="290" height="3" fill="#4C3D7A" opacity=".6"/>')
    b.append('<rect x="470" y="262" width="110" height="10" rx="3" fill="#2B2345"/>')
    b.append('<rect x="600" y="262" width="18" height="12" rx="6" fill="#2B2345"/>')
    b.append('<path d="M436 254h28l-4 -26h-20z" fill="#2B2345"/>')
    for d in ["M450 230c-16-18-14-40-2-56 6 22 8 36 2 56z", "M450 230c6-24 22-36 32-38-4 18-14 30-32 38z",
              "M450 230c-20-6-30-20-34-36 16 4 28 16 34 36z"]:
        b.append(f'<path d="{d}" fill="#1D3B2C"/>')
    # lamp
    b.append('<path d="M660 254v-70l-16-20" stroke="#3E3266" stroke-width="4" fill="none" stroke-linecap="round"/>')
    b.append('<path d="M630 158l26-10 8 18z" fill="#3E3266"/>')
    b.append('<circle cx="650" cy="170" r="22" fill="#FDE68A" opacity=".25" filter="url(#soft)"/>')
    b.append('</g>')
    b.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="26" fill="none" stroke="#4C3D7A"/>')

    # right: stat cards
    b.append(f'<rect x="712" y="34" width="250" height="138" rx="18" fill="{CARD}" stroke="url(#edge)"/>')
    b.append(text(736, 86, "4.00", 38, WHITE, 800, extra='letter-spacing="-1"'))
    b.append(text(736, 108, "GPA · M.S. CS @ ASU", 12.5, MUTED))
    b.append(arrow_dot(932, 64, 14, kind="arrow-up"))
    b.append('<path d="M736 150c26 0 34-14 58-14s32 12 56 4 36-26 64-30" fill="none" stroke="url(#txt)" '
             'stroke-width="3" stroke-linecap="round" filter="url(#glow)"/>')

    b.append(f'<rect x="712" y="188" width="250" height="138" rx="18" fill="{CARD}" stroke="url(#edge)"/>')
    b.append(icon("send", 736, 212, 26, WHITE, 1.8))
    b.append(text(736, 272, "Let's Build", 19, WHITE, 700))
    b.append(text(736, 296, "Something Great", 19, WHITE, 700))
    b.append(arrow_dot(930, 284, 16))
    return svg(W, H, "\n".join(b), clip)


# ----------------------------------------------------------------- section headers


def header(kicker, title, right=None, button=None):
    W, H = 1000, 100
    b = [f'<rect width="{W}" height="{H}" rx="22" fill="{BG}" stroke="{LINE}"/>']
    b.append(eyebrow(40, 42, kicker))
    b.append(text(40, 78, title, 30, WHITE, 800, extra='letter-spacing="-.6"'))
    if right:
        b.append(f'<line x1="686" y1="40" x2="686" y2="76" stroke="#4C3D7A"/>')
        b.append(f'<line x1="686" y1="58" x2="704" y2="58" stroke="#4C3D7A"/>')
        for i, s in enumerate(right):
            b.append(text(718, 54 + i * 18, s, 13, MUTED))
    if button:
        w = 186
        b.append(f'<rect x="{960 - w + .5}" y="40.5" width="{w - 1}" height="35" rx="17.5" fill="none" stroke="#5B5375"/>')
        b.append(text(960 - w + 20, 63, button, 13.5, WHITE, 600))
        b.append(icon("arrow", 960 - 34, 51, 14, WHITE, 2))
    return svg(W, H, "\n".join(b))


# ----------------------------------------------------------------- service cards


SERVICES = [
    ("sparkle", ["Agentic AI &amp;", "RAG Systems"], ["LangGraph agents grounded", "in your own data."], True),
    ("monitor", ["Full-Stack", "Development"], ["React + FastAPI apps that", "are tested and shipped."], False),
    ("layers", ["ML Models &amp;", "Fine-Tuning"], ["PyTorch, LoRA / QLoRA and", "on-device inference."], False),
    ("db", ["Cloud &amp;", "Data Systems"], ["Distributed databases,", "Docker and CI/CD."], False),
]


def service_card(ic, title, desc, hot):
    W, H = 240, 190
    defs = ('<linearGradient id="hot" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8B5CF6"/>'
            '<stop offset="1" stop-color="#5B21B6"/></linearGradient>')
    b = []
    if hot:
        b.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="url(#hot)" stroke="#C4B5FD" stroke-opacity=".7"/>')
        b.append('<circle cx="200" cy="30" r="70" fill="#E879F9" opacity=".25" filter="url(#soft)"/>')
    else:
        b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{CARD}" stroke="url(#edge)"/>')
    b.append(icon(ic, 24, 24, 32, WHITE, 1.7))
    b.append(arrow_dot(208, 36, 14, "#FFFFFF" if hot else "#2B2345", P3 if hot else WHITE))
    for i, s in enumerate(title):
        b.append(text(24, 100 + i * 22, s, 17.5, WHITE, 700))
    for i, s in enumerate(desc):
        b.append(text(24, 150 + i * 18, s, 12.5, "#EDE9FE" if hot else MUTED))
    return svg(W, H, "\n".join(b), defs)


# ----------------------------------------------------------------- project cards


def screen_codelens(c):
    return [
        text(82, 104, "Ask your data", 11, WHITE, 700),
        text(82, 117, "in plain English", 11, c, 700),
        f'<rect x="82" y="126" width="130" height="16" rx="8" fill="#1F1838" stroke="{c}" stroke-opacity=".5"/>',
        text(90, 137.5, "top 5 regions by revenue?", 7.5, MUTED),
        f'<rect x="196" y="128" width="12" height="12" rx="6" fill="{c}"/>',
        *[f'<rect x="82" y="{150 + i * 9}" width="{150 - i * 12}" height="5" rx="2" fill="{c}" opacity="{.8 - i * .15}"/>' for i in range(5)],
        f'<rect x="232" y="104" width="52" height="40" rx="5" fill="#1F1838"/>',
        text(240, 118, "SELECT", 7, c, 700), text(240, 129, "read-only", 7, MUTED), text(240, 139, "audited", 7, MUTED),
    ]


def screen_sparkyfi(c):
    return [
        text(82, 106, "Grow your money", 11, WHITE, 700),
        text(82, 119, "with grounded advice", 11, c, 700),
        f'<path d="M82 190c20-4 26-22 46-24s26 10 46-8 30-30 50-34 30-6 40-14" fill="none" stroke="{c}" stroke-width="2.5" filter="url(#glow)"/>',
        f'<path d="M82 190c20-4 26-22 46-24s26 10 46-8 30-30 50-34 30-6 40-14V200H82z" fill="{c}" opacity=".12"/>',
        f'<rect x="210" y="96" width="74" height="22" rx="11" fill="#1F1838"/>',
        f'<circle cx="222" cy="107" r="5" fill="{c}"/>', text(232, 110, "Voice AI", 8, WHITE, 600),
        f'<rect x="82" y="130" width="70" height="14" rx="7" fill="{c}"/>', text(90, 140, "Get my plan", 7.5, "#0B0914", 700),
    ]


def screen_geodb(c):
    pts = [(110, 140), (160, 118), (205, 150), (250, 124), (140, 178), (232, 178)]
    out = [text(82, 106, "Multi-region health records", 10, WHITE, 700)]
    for i, (x1, y1) in enumerate(pts):
        for x2, y2 in pts[i + 1:]:
            out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-opacity=".25"/>')
    for x, y in pts:
        out.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" opacity=".18"/><circle cx="{x}" cy="{y}" r="4" fill="{c}" class="pulse"/>')
    out.append(text(256, 196, "99% up", 8, c, 700))
    return out


def screen_slm(c):
    return [
        text(82, 106, "On-device moderation", 11, WHITE, 700),
        f'<rect x="82" y="116" width="128" height="22" rx="8" fill="#1F1838"/>',
        text(90, 130, "this is a friendly message", 7.5, MUTED),
        f'<rect x="214" y="120" width="44" height="14" rx="7" fill="#4ADE80" opacity=".2"/>',
        text(236, 130, "safe", 7.5, "#4ADE80", 700, "middle"),
        f'<rect x="82" y="146" width="128" height="22" rx="8" fill="#1F1838"/>',
        f'<rect x="90" y="154" width="90" height="6" rx="3" fill="{MUTED}" opacity=".5"/>',
        f'<rect x="214" y="150" width="44" height="14" rx="7" fill="{c}" opacity=".25"/>',
        text(236, 160, "flagged", 7.5, c, 700, "middle"),
        text(82, 190, "QLoRA 4-bit · 0 bytes leave device", 7.5, c, 600),
    ]


def screen_cart(c):
    out = [text(82, 106, "Smart cart vision", 11, WHITE, 700)]
    out.append(f'<rect x="96" y="118" width="64" height="48" rx="3" fill="none" stroke="{c}" stroke-width="1.5"/>')
    out.append(text(98, 115, "apple 0.95", 7, c, 700))
    out.append(f'<rect x="176" y="130" width="40" height="40" rx="3" fill="none" stroke="#4ADE80" stroke-width="1.5"/>')
    out.append(text(178, 127, "path clear", 7, "#4ADE80", 700))
    out.append(f'<circle cx="252" cy="150" r="30" fill="none" stroke="{c}" stroke-opacity=".3"/>')
    out.append(f'<circle cx="252" cy="150" r="18" fill="none" stroke="{c}" stroke-opacity=".3"/>')
    out.append(f'<path d="M252 150l26-14" stroke="{c}" stroke-width="2" class="pulse"/>')
    out.append(text(82, 192, "YOLOv5 · OpenCV · RFID", 7.5, MUTED))
    return out


def screen_agent(c):
    out = [text(82, 106, "Agent in production", 11, WHITE, 700),
           text(82, 119, "what can it touch?", 9, c, 600)]
    rows = [("read:db", True), ("write:db", False), ("deploy", False), ("send:email", True)]
    for i, (lab, on) in enumerate(rows):
        y = 132 + i * 16
        out.append(text(82, y + 8, lab, 8, MUTED, 600))
        out.append(f'<rect x="140" y="{y}" width="22" height="11" rx="5.5" fill="{c if on else "#2B2345"}"/>')
        out.append(f'<circle cx="{156 if on else 146}" cy="{y + 5.5}" r="4" fill="#fff"/>')
    out.append(f'<rect x="184" y="128" width="98" height="64" rx="6" fill="#1F1838"/>')
    out.append(text(192, 144, "incident risk", 8, MUTED))
    out.append(text(192, 166, "LOW", 18, c, 800))
    out.append(f'<rect x="192" y="174" width="80" height="5" rx="2.5" fill="#2B2345"/><rect x="192" y="174" width="22" height="5" rx="2.5" fill="{c}"/>')
    return out


PROJECTS = [
    ("codelens", "CodeLens", "Natural Language → SQL", "#A78BFA", screen_codelens),
    ("sparkyfi", "Sparkyfi", "Agentic AI Financial Advisor", "#4ADE80", screen_sparkyfi),
    ("geodb", "GeoHealth DB", "Geo-Distributed Database", "#22D3EE", screen_geodb),
    ("slm", "SafeSpeech SLM", "On-Device Hate Speech AI", "#F472B6", screen_slm),
    ("cart", "Smart Cart", "Autonomous Navigation", "#FBBF24", screen_cart),
    ("agentsim", "Agent Sim", "AI Permissions Simulation", "#818CF8", screen_agent),
]


def project_card(name, sub, c, screen):
    W, H = 320, 240
    b = [f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{CARD}" stroke="url(#edge)"/>']
    b.append(f'<ellipse cx="160" cy="226" rx="120" ry="26" fill="{c}" opacity=".22" filter="url(#soft)"/>')
    b.append(f'<path d="M20 22l6 0-6 16h-6z" fill="{c}"/><path d="M28 22l6 0-6 16h-6z" fill="{c}" opacity=".6"/>')
    b.append(text(42, 36, name, 15, WHITE, 700))
    b.append(text(20, 56, sub, 11.5, MUTED))
    b.append(icon("external", 284, 20, 18, MUTED, 1.8))
    # laptop
    b.append('<rect x="64" y="82" width="232" height="128" rx="8" fill="#1E1833" stroke="#3E3266"/>')
    b.append('<rect x="72" y="90" width="216" height="112" rx="4" fill="#0C0918"/>')
    b.append(f'<g clip-path="url(#scr)">{"".join(screen(c))}</g>')
    b.append('<path d="M40 210h280l-12 14H52z" fill="#2B2345"/>')
    b.append('<path d="M156 210h48l-3 4h-42z" fill="#3E3266"/>')
    defs = '<clipPath id="scr"><rect x="72" y="90" width="216" height="112" rx="4"/></clipPath>'
    return svg(W, H, "\n".join(b), defs)


# ----------------------------------------------------------------- featured wide card


def project_wide():
    """Full-width featured card for gpt2-cuda, with its real T4 benchmark numbers."""
    W, H = 1000, 270
    c = "#A3E635"
    b = [f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="{CARD}" stroke="url(#edge)"/>']
    b.append(f'<ellipse cx="760" cy="250" rx="220" ry="30" fill="{c}" opacity=".18" filter="url(#soft)"/>')
    b.append(f'<path d="M34 30l7 0-7 18h-7z" fill="{c}"/><path d="M43 30l7 0-7 18h-7z" fill="{c}" opacity=".6"/>')
    b.append(text(58, 46, "gpt2-cuda", 20, WHITE, 800))
    b.append(f'<rect x="166" y="30" width="74" height="20" rx="10" fill="{c}" fill-opacity=".15" stroke="{c}" stroke-opacity=".5"/>')
    b.append(text(203, 44, "FEATURED", 9.5, c, 800, "middle", 'letter-spacing="1.2"'))
    b.append(text(34, 72, "Custom CUDA kernels for GPT-2 inference", 13, MUTED))
    lines = ["Replaced GPT-2's slowest non-matmul ops with hand-written",
             "CUDA kernels: LayerNorm, fused bias + GELU, causal softmax",
             "and FlashAttention-style fused attention, bound to PyTorch",
             "as a C++ extension, plus a KV cache and a SYCL port."]
    for i, s in enumerate(lines):
        b.append(text(34, 106 + i * 20, s, 13.5, "#DCD7EE"))
    chips = [("2.60×", "faster than HF eager"), ("1.94×", "vs PyTorch baseline"), ("T4", "sm_75 · benchmarked")]
    x = 34
    for big, small in chips:
        b.append(f'<rect x="{x}" y="190" width="160" height="56" rx="12" fill="#1A1430" stroke="#3E3266"/>')
        b.append(text(x + 14, 215, big, 20, c, 800))
        b.append(text(x + 14, 234, small, 11, MUTED))
        x += 170
    b.append(icon("external", 948, 28, 20, MUTED, 1.8))

    # laptop with tokens/sec bar chart (B=1, T=32, 64 new tokens)
    b.append('<rect x="560" y="44" width="380" height="186" rx="10" fill="#1E1833" stroke="#3E3266"/>')
    b.append('<rect x="570" y="54" width="360" height="166" rx="5" fill="#0C0918"/>')
    b.append(text(586, 78, "Tokens / sec · GPT-2 124M", 11.5, WHITE, 700))
    b.append(text(914, 78, "B=1, T=32", 9.5, MUTED, 500, "end"))
    bars = [("HF eager", 122.2, "#4C3D7A"), ("torch.compile", 195.1, "#5B4A8F"),
            ("ours · torch", 164.0, "#6D5AA8"), ("ours · cuda_flash", 318.0, c)]
    for i, (lab, v, col) in enumerate(bars):
        y = 96 + i * 30
        bw = v / 318.0 * 190
        b.append(text(586, y + 13, lab, 9.5, MUTED, 600))
        b.append(f'<rect x="680" y="{y + 2}" width="{bw:.1f}" height="16" rx="4" fill="{col}"'
                 + (' filter="url(#glow)"' if col == c else '') + '/>')
        b.append(text(680 + bw + 8, y + 14, f"{v:g}", 10, WHITE if col == c else MUTED, 700))
    b.append('<path d="M530 230h440l-16 18H546z" fill="#2B2345"/>')
    b.append('<path d="M720 230h60l-4 5h-52z" fill="#3E3266"/>')
    return svg(W, H, "\n".join(b))


# ----------------------------------------------------------------- tech stack


STACK = [
    ("Languages", ["Python", "Java", "TypeScript", "JavaScript", "SQL", "Linux"]),
    ("AI / ML", ["PyTorch", "TensorFlow", "Hugging Face", "LangChain", "LangGraph", "Azure OpenAI",
                 "RAG", "MCP", "LoRA / QLoRA", "OpenCV", "YOLOv5"]),
    ("Backend", ["FastAPI", "Spring Boot", "Django", "Flask", "Redis", "REST", "OAuth 2.0", "Microservices"]),
    ("Frontend", ["React", "TypeScript", "HTML / CSS"]),
    ("Cloud & DevOps", ["AWS", "GCP", "Azure", "Docker", "Kubernetes", "GitHub Actions", "Jenkins", "Vercel"]),
    ("Data", ["PostgreSQL", "MySQL", "MongoDB", "CockroachDB", "Pinecone", "Spark", "Kafka"]),
]


def stack():
    W = 1000
    b = []
    y = 120
    for cat, items in STACK:
        b.append(text(40, y + 20, cat.replace("&", "&amp;"), 13.5, "#DCD7EE", 700))
        x = 200
        for it in items:
            w = len(it) * 7.4 + 28
            if x + w > 962:
                x, y = 200, y + 38
            b.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="#1A1430" stroke="#3E3266"/>')
            b.append(text(x + w / 2, y + 19.5, it, 12.5, "#E4E0F2", 600, "middle"))
            x += w + 8
        y += 50
    H = y + 14
    head = [panel(W, H), eyebrow(40, 50, "TECH STACK"),
            text(40, 88, "Tools I Build With", 30, WHITE, 800, extra='letter-spacing="-.6"')]
    return svg(W, H, "\n".join(head + b))


# ----------------------------------------------------------------- CTA


def cta():
    W, H = 1000, 150
    b = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="url(#ctabg)" stroke="url(#txt)" stroke-opacity=".6"/>',
         '<circle cx="860" cy="75" r="120" fill="#7C3AED" opacity=".35" filter="url(#soft)"/>',
         '<circle cx="80" cy="75" r="30" fill="#1F1838" stroke="#4C3D7A"/>',
         icon("send", 66, 61, 28, P1, 1.8),
         text(134, 70, "Have a Project in Mind?", 28, WHITE, 800, extra='letter-spacing="-.5"'),
         text(134, 98, "Let's turn your idea into an intelligent, reliable product.", 14.5, MUTED),
         pill_button(774, 52, 186, 48, "Get in Touch", True, 15)]
    defs = ('<linearGradient id="ctabg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#110D1F"/>'
            '<stop offset="1" stop-color="#1E1440"/></linearGradient>')
    return svg(W, H, "\n".join(b), defs)


# ----------------------------------------------------------------- build


def main():
    OUT.mkdir(exist_ok=True)
    files = {
        "hero.svg": hero(),
        "about.svg": about(),
        "h-services.svg": header("SERVICES", "How I Can Help You",
                                 right=["End-to-end AI and software, from", "first idea to production."]),
        "h-projects.svg": header("FEATURED WORK", "Selected Projects", button="View All Projects"),
        "h-activity.svg": header("GITHUB ACTIVITY", "My Contributions",
                                 right=["Every square is a day of commits,", "reviews and pull requests."]),
        "stack.svg": stack(),
        "cta.svg": cta(),
    }
    for i, (ic, t, d, hot) in enumerate(SERVICES, 1):
        files[f"svc-{i}.svg"] = service_card(ic, t, d, hot)
    files["proj-gpt2cuda.svg"] = project_wide()
    for slug, name, sub, c, scr in PROJECTS:
        files[f"proj-{slug}.svg"] = project_card(name, sub, c, scr)
    for name, content in files.items():
        (OUT / name).write_text(content)
    print(f"wrote {len(files)} files to {OUT}")


if __name__ == "__main__":
    main()
