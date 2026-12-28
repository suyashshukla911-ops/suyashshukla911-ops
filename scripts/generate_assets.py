"""Generate bespoke, Camo-safe animated SVGs (dark + light pairs) for Suyash Shukla's GitHub profile."""

from __future__ import annotations

import html
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
PROJECTS_DIR = ASSETS / "projects"

FONT_DISPLAY = "'Space Grotesk', 'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Cascadia Code', ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "bg": "#070A0F",
        "bg_alt": "#0B1018",
        "surface": "#101722",
        "surface_2": "#151F2B",
        "border": "#273548",
        "border_hi": "#395674",
        "text": "#F5F8FC",
        "text_sub": "#AAB7C6",
        "text_muted": "#748397",
        "accent": "#59E6FF",
        "accent_deep": "#18BEDA",
        "accent_2": "#A695FF",
        "success": "#59D68A",
        "warning": "#F5C76A",
        "danger": "#FF6B78",
        "grid_opacity": "0.14",
        "orb_opacity": "0.22",
        "badge_bg": "#0D1A24",
        "pill_bg": "#111A26",
        "term_bar": "#0D131C",
        "card_top": "#121C2A",
        "card_bot": "#0C121B",
        "shadow": "#000000",
        "shadow_op": "0.45",
        "node_line": "#59E6FF",
        "node_line_op": "0.18",
        "scan_op": "0.09",
    },
    "light": {
        "bg": "#FBF6EE",
        "bg_alt": "#F2EBDD",
        "surface": "#FFFFFF",
        "surface_2": "#F0E6D6",
        "border": "#D2C1AC",
        "border_hi": "#B39D82",
        "text": "#29241E",
        "text_sub": "#52493E",
        "text_muted": "#7A6F61",
        "accent": "#167F88",
        "accent_deep": "#0F5E65",
        "accent_2": "#76658F",
        "success": "#247A4B",
        "warning": "#9A6B16",
        "danger": "#B83B48",
        "grid_opacity": "0.24",
        "orb_opacity": "0.14",
        "badge_bg": "#E7F3F2",
        "pill_bg": "#EFE5D6",
        "term_bar": "#EAE0D0",
        "card_top": "#FFFFFF",
        "card_bot": "#F6EFE3",
        "shadow": "#6E5B42",
        "shadow_op": "0.10",
        "node_line": "#167F88",
        "node_line_op": "0.16",
        "scan_op": "0.07",
    },
}


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def write_svg(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# 1. Hero Constellation Banner (830 x 272)
# ---------------------------------------------------------------------------

def build_hero(mode: str) -> str:
    t = THEMES[mode]
    nodes = [
        (540, 48, 3.0, t["accent"], 0.0),
        (612, 34, 2.2, t["accent_2"], 0.7),
        (686, 56, 2.8, t["accent"], 1.3),
        (764, 40, 2.2, t["accent_2"], 0.4),
        (798, 98, 3.0, t["accent"], 1.9),
        (734, 122, 2.4, t["accent_2"], 0.9),
        (650, 108, 2.0, t["accent"], 2.1),
        (574, 118, 2.6, t["accent_2"], 1.5),
        (600, 186, 2.4, t["accent"], 0.3),
        (692, 198, 3.0, t["accent_2"], 1.1),
        (776, 178, 2.2, t["accent"], 1.7),
        (742, 238, 2.6, t["accent_2"], 0.6),
        (632, 240, 2.0, t["accent"], 2.3),
        (518, 214, 2.2, t["accent_2"], 1.4),
        (468, 72, 1.8, t["accent"], 2.0),
        (88, 228, 1.8, t["accent"], 0.5),
        (164, 248, 1.6, t["accent_2"], 1.2),
        (42, 174, 1.6, t["accent_2"], 2.2),
    ]
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 0),
        (2, 5), (1, 6), (6, 8), (7, 8), (5, 9), (6, 9), (4, 10), (5, 10),
        (9, 10), (9, 11), (10, 11), (8, 12), (9, 12), (11, 12), (8, 13),
        (7, 14), (0, 14), (15, 16), (15, 17),
    ]

    edge_svg = []
    for i, (a, b) in enumerate(edges):
        x1, y1 = nodes[a][0], nodes[a][1]
        x2, y2 = nodes[b][0], nodes[b][1]
        edge_svg.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{t["node_line"]}" stroke-width="1" stroke-opacity="{t["node_line_op"]}" '
            f'class="edge" style="animation-delay:{(i % 7) * 0.45:.2f}s"/>'
        )

    node_svg = []
    for i, (x, y, r, color, delay) in enumerate(nodes):
        cls = "node-a" if i % 2 == 0 else "node-b"
        node_svg.append(
            f'<g class="{cls}" style="animation-delay:{delay:.2f}s">'
            f'<circle cx="{x}" cy="{y}" r="{r * 2.6:.1f}" fill="{color}" opacity="0.16"/>'
            f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{color}" opacity="0.92"/>'
            f'</g>'
        )

    # Rotating cyber hexagon emblem center at (692, 134)
    hex_pts_outer = []
    hex_pts_inner = []
    for k in range(6):
        ang = math.radians(60 * k - 30)
        hex_pts_outer.append(f"{692 + 54 * math.cos(ang):.1f},{134 + 54 * math.sin(ang):.1f}")
        hex_pts_inner.append(f"{692 + 37 * math.cos(ang):.1f},{134 + 37 * math.sin(ang):.1f}")

    pills = [
        ("M.Sc. AI &amp; Cyber · SJU", 180, t["accent"]),
        ("Cyber HEX · Tech Lead", 172, t["accent_2"]),
        ("IEEE RAS · Logistics", 168, t["success"]),
        ("Bengaluru, IN", 124, t["warning"]),
    ]
    pill_parts = []
    px = 38
    for label, pw, dot_c in pills:
        pill_parts.append(
            f'<g transform="translate({px}, 200)">'
            f'<rect width="{pw}" height="28" rx="14" fill="{t["pill_bg"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<circle cx="15" cy="14" r="3.5" fill="{dot_c}"/>'
            f'<text x="27" y="17.8" font-family="{FONT_MONO}" font-size="10" font-weight="500" fill="{t["text_sub"]}">{label}</text>'
            f'</g>'
        )
        px += pw + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 272" width="100%" height="100%" role="img" aria-label="Suyash Shukla — Cybersecurity and AI Engineer">
  <defs>
    <linearGradient id="bgGrad-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["bg"]}"/>
      <stop offset="55%" stop-color="{t["bg_alt"]}"/>
      <stop offset="100%" stop-color="{t["bg"]}"/>
    </linearGradient>
    <radialGradient id="orbCyan-{mode}" cx="82%" cy="32%" r="48%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{t["orb_opacity"]}"/>
      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbViolet-{mode}" cx="22%" cy="88%" r="46%">
      <stop offset="0%" stop-color="{t["accent_2"]}" stop-opacity="{t["orb_opacity"]}"/>
      <stop offset="100%" stop-color="{t["accent_2"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="nameGrad-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["text"]}"/>
      <stop offset="58%" stop-color="{t["accent"]}"/>
      <stop offset="100%" stop-color="{t["accent_2"]}"/>
    </linearGradient>
    <linearGradient id="barGrad-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0"/>
      <stop offset="28%" stop-color="{t["accent"]}"/>
      <stop offset="68%" stop-color="{t["accent_2"]}"/>
      <stop offset="100%" stop-color="{t["accent_2"]}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="sweepGrad-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t["accent"]}" stop-opacity="{t["scan_op"]}"/>
      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="grid-{mode}" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t["border"]}" stroke-width="0.6" stroke-opacity="{t["grid_opacity"]}"/>
    </pattern>
    <clipPath id="cardClip-{mode}">
      <rect x="1" y="1" width="828" height="270" rx="16"/>
    </clipPath>
    <style>
      .pulse-dot {{ animation: pulseDot 2.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
      .node-a {{ animation: driftA 6.5s ease-in-out infinite; }}
      .node-b {{ animation: driftB 7.8s ease-in-out infinite; }}
      .edge {{ animation: edgeGlow 5s ease-in-out infinite; }}
      .ring-cw {{ animation: spinCW 28s linear infinite; transform-origin: 692px 134px; }}
      .ring-ccw {{ animation: spinCCW 20s linear infinite; transform-origin: 692px 134px; }}
      .scan {{ animation: scanMove 9s ease-in-out infinite; }}
      .beam {{ animation: beamSlide 5.5s ease-in-out infinite; }}
      .caret {{ animation: blink 1.05s steps(1) infinite; }}
      .role1 {{ animation: roleCycle1 12s infinite; }}
      .role2 {{ animation: roleCycle2 12s infinite; }}
      .role3 {{ animation: roleCycle3 12s infinite; }}
      .role4 {{ animation: roleCycle4 12s infinite; }}
      @keyframes pulseDot {{
        0%, 100% {{ transform: scale(1); opacity: 0.9; }}
        50% {{ transform: scale(2.1); opacity: 0.15; }}
      }}
      @keyframes driftA {{
        0%, 100% {{ transform: translate(0px, 0px); opacity: 0.9; }}
        50% {{ transform: translate(3px, -5px); opacity: 0.55; }}
      }}
      @keyframes driftB {{
        0%, 100% {{ transform: translate(0px, 0px); opacity: 0.7; }}
        50% {{ transform: translate(-4px, 4px); opacity: 1; }}
      }}
      @keyframes edgeGlow {{
        0%, 100% {{ opacity: 0.45; }}
        50% {{ opacity: 1; }}
      }}
      @keyframes spinCW {{
        from {{ transform: rotate(0deg); }}
        to {{ transform: rotate(360deg); }}
      }}
      @keyframes spinCCW {{
        from {{ transform: rotate(360deg); }}
        to {{ transform: rotate(0deg); }}
      }}
      @keyframes scanMove {{
        0% {{ transform: translateX(-240px); }}
        50% {{ transform: translateX(880px); }}
        100% {{ transform: translateX(-240px); }}
      }}
      @keyframes beamSlide {{
        0% {{ transform: translateX(-320px); }}
        100% {{ transform: translateX(860px); }}
      }}
      @keyframes blink {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      @keyframes roleCycle1 {{
        0%, 20% {{ opacity: 1; transform: translateY(0px); }}
        24%, 96% {{ opacity: 0; transform: translateY(-6px); }}
        100% {{ opacity: 1; transform: translateY(0px); }}
      }}
      @keyframes roleCycle2 {{
        0%, 24% {{ opacity: 0; transform: translateY(6px); }}
        28%, 45% {{ opacity: 1; transform: translateY(0px); }}
        49%, 100% {{ opacity: 0; transform: translateY(-6px); }}
      }}
      @keyframes roleCycle3 {{
        0%, 49% {{ opacity: 0; transform: translateY(6px); }}
        53%, 70% {{ opacity: 1; transform: translateY(0px); }}
        74%, 100% {{ opacity: 0; transform: translateY(-6px); }}
      }}
      @keyframes roleCycle4 {{
        0%, 74% {{ opacity: 0; transform: translateY(6px); }}
        78%, 95% {{ opacity: 1; transform: translateY(0px); }}
        99%, 100% {{ opacity: 0; transform: translateY(-6px); }}
      }}
    </style>
  </defs>

  <g clip-path="url(#cardClip-{mode})">
    <rect x="0" y="0" width="830" height="272" fill="url(#bgGrad-{mode})"/>
    <rect x="0" y="0" width="830" height="272" fill="url(#grid-{mode})"/>
    <rect x="0" y="0" width="830" height="272" fill="url(#orbCyan-{mode})"/>
    <rect x="0" y="0" width="830" height="272" fill="url(#orbViolet-{mode})"/>

    <!-- Subtle radar scan sweep -->
    <rect class="scan" x="0" y="0" width="180" height="272" fill="url(#sweepGrad-{mode})"/>

    <!-- Constellation network -->
    <g>{"".join(edge_svg)}</g>
    <g>{"".join(node_svg)}</g>

    <!-- Orbital cyber hexagon emblem -->
    <g opacity="0.88">
      <circle class="ring-cw" cx="692" cy="134" r="68" fill="none" stroke="{t["accent"]}" stroke-width="1" stroke-dasharray="10 10 2 10" stroke-opacity="0.38"/>
      <circle class="ring-ccw" cx="692" cy="134" r="46" fill="none" stroke="{t["accent_2"]}" stroke-width="1.2" stroke-dasharray="18 8 4 8" stroke-opacity="0.48"/>
      <polygon points="{' '.join(hex_pts_outer)}" fill="{t["surface"]}" fill-opacity="0.58" stroke="{t["accent"]}" stroke-width="1.2" stroke-opacity="0.65"/>
      <polygon points="{' '.join(hex_pts_inner)}" fill="none" stroke="{t["accent_2"]}" stroke-width="1" stroke-opacity="0.55"/>
      <!-- Shield + core mark -->
      <path d="M692 112 L708 119 V134 C708 145 701 153 692 157 C683 153 676 145 676 134 V119 Z" fill="{t["badge_bg"]}" stroke="{t["accent"]}" stroke-width="1.8"/>
      <path d="M686 134 L690.5 138.5 L699 129.5" fill="none" stroke="{t["success"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    <text x="792" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.4" fill="{t["text_muted"]}">SYS://2026</text>

    <!-- Top status badge -->
    <g transform="translate(38, 30)">
      <rect width="318" height="26" rx="13" fill="{t["badge_bg"]}" stroke="{t["border_hi"]}" stroke-width="1"/>
      <circle cx="15" cy="13" r="4" fill="{t["success"]}" class="pulse-dot"/>
      <circle cx="15" cy="13" r="3.4" fill="{t["success"]}"/>
      <text x="27" y="16.8" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.9" fill="{t["accent"]}">SEEKING CYBERSECURITY &amp; AI INTERNSHIPS</text>
    </g>

    <!-- Name wordmark -->
    <text x="38" y="114" font-family="{FONT_DISPLAY}" font-size="48" font-weight="800" letter-spacing="-1.2" fill="url(#nameGrad-{mode})">SUYASH SHUKLA</text>

    <!-- Cycling typed role subtitle -->
    <text x="38" y="145" font-family="{FONT_MONO}" font-size="13.5" font-weight="600" fill="{t["accent_2"]}">&gt;_</text>
    <g font-family="{FONT_MONO}" font-size="14" font-weight="500" fill="{t["text"]}">
      <text x="62" y="145" class="role1">Cybersecurity &amp; AI Systems Engineer<tspan class="caret" fill="{t["accent"]}"> _</tspan></text>
      <text x="62" y="145" class="role2" opacity="0">Autonomous SOC · Validated LLM Pipelines<tspan class="caret" fill="{t["accent"]}"> _</tspan></text>
      <text x="62" y="145" class="role3" opacity="0">Embedded IoT · e-VTOL Sim · FinTech AI<tspan class="caret" fill="{t["accent"]}"> _</tspan></text>
      <text x="62" y="145" class="role4" opacity="0">Top 40 / 700 · Autonomous Agentic Hacks<tspan class="caret" fill="{t["accent"]}"> _</tspan></text>
    </g>

    <!-- Concise value proposition -->
    <text x="38" y="176" font-family="{FONT_DISPLAY}" font-size="13.5" fill="{t["text_sub"]}">From edge sensors &amp; e-VTOL control to autonomous SOC pipelines.</text>

    <!-- Pills row -->
    {"".join(pill_parts)}

    <!-- Bottom corner label -->
    <text x="792" y="250" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.2" fill="{t["text_muted"]}">PORTFOLIO · GITHUB · BENGALURU</text>

    <!-- Subtle accent bar -->
    <rect x="0" y="268" width="830" height="4" fill="{t["surface_2"]}"/>
    <rect class="beam" x="0" y="268" width="280" height="4" rx="2" fill="url(#barGrad-{mode})"/>
  </g>

  <rect x="1" y="1" width="828" height="270" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1.2"/>
</svg>'''


# ---------------------------------------------------------------------------
# 2. Animated Pulse Divider (830 x 20)
# ---------------------------------------------------------------------------

def build_divider(mode: str) -> str:
    t = THEMES[mode]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 20" width="100%" height="100%" role="presentation">
  <defs>
    <linearGradient id="divLine-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["border"]}" stop-opacity="0"/>
      <stop offset="18%" stop-color="{t["border"]}" stop-opacity="0.9"/>
      <stop offset="50%" stop-color="{t["accent"]}" stop-opacity="0.9"/>
      <stop offset="82%" stop-color="{t["border"]}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{t["border"]}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="bead-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t["accent"]}"/>
      <stop offset="100%" stop-color="{t["accent_2"]}" stop-opacity="0"/>
    </linearGradient>
    <style>
      .glider {{ animation: glide 4.8s ease-in-out infinite; }}
      @keyframes glide {{
        0% {{ transform: translateX(-140px); }}
        50% {{ transform: translateX(830px); }}
        100% {{ transform: translateX(-140px); }}
      }}
    </style>
  </defs>
  <rect x="0" y="9" width="830" height="1.5" fill="url(#divLine-{mode})"/>
  <rect class="glider" x="0" y="8" width="120" height="3.5" rx="2" fill="url(#bead-{mode})"/>
  <circle cx="415" cy="9.8" r="2.6" fill="{t["accent_2"]}" opacity="0.85"/>
</svg>'''


# ---------------------------------------------------------------------------
# 3. Animated Terminal Boot-Up / Dev OS Card (830 x 252)
# ---------------------------------------------------------------------------

def build_terminal(mode: str) -> str:
    t = THEMES[mode]
    lines = [
        (0.2, f'<tspan fill="{t["success"]}">$</tspan> <tspan fill="{t["text"]}">whoami --full</tspan>'),
        (0.6, f'<tspan fill="{t["accent"]}">Suyash Shukla</tspan> <tspan fill="{t["text_muted"]}">|</tspan> <tspan fill="{t["text_sub"]}">M.Sc. AI &amp; Cybersecurity · St. Joseph&#39;s University, Bengaluru</tspan>'),
        (1.1, f'<tspan fill="{t["success"]}">$</tspan> <tspan fill="{t["text"]}">cat profile.json</tspan>'),
        (1.4, f'<tspan fill="{t["text_muted"]}">{{</tspan>'),
        (1.7, f'  <tspan fill="{t["accent_2"]}">&quot;role&quot;</tspan><tspan fill="{t["text_muted"]}">:</tspan> <tspan fill="{t["text"]}">&quot;Cybersecurity &amp; AI Intern @ Thaejus Aerodyne&quot;</tspan><tspan fill="{t["text_muted"]}">,</tspan>'),
        (2.0, f'  <tspan fill="{t["accent_2"]}">&quot;background&quot;</tspan><tspan fill="{t["text_muted"]}">:</tspan> <tspan fill="{t["text"]}">&quot;B.Sc. Electronics &amp; CS · PLC/HMI · ESP32 · SOC&quot;</tspan><tspan fill="{t["text_muted"]}">,</tspan>'),
        (2.3, f'  <tspan fill="{t["accent_2"]}">&quot;leadership&quot;</tspan><tspan fill="{t["text_muted"]}">:</tspan> <tspan fill="{t["text"]}">[&quot;IEEE RAS Logistics Head&quot;, &quot;Cyber HEX Tech Lead&quot;]</tspan><tspan fill="{t["text_muted"]}">,</tspan>'),
        (2.6, f'  <tspan fill="{t["accent_2"]}">&quot;highlight&quot;</tspan><tspan fill="{t["text_muted"]}">:</tspan> <tspan fill="{t["warning"]}">&quot;Top 40 / 700 · Autonomous Hacks Agentic Hackathon&quot;</tspan>'),
        (2.9, f'<tspan fill="{t["text_muted"]}">}}</tspan>'),
        (3.4, f'<tspan fill="{t["success"]}">$</tspan> <tspan fill="{t["text"]}">./mission --focus</tspan>'),
        (3.8, f'<tspan fill="{t["accent"]}">-&gt;</tspan> <tspan fill="{t["text_sub"]}">Analyze traffic, validate LLM reasoning &amp; ship resilient end-to-end systems.</tspan>'),
    ]

    line_svg = []
    y = 66
    for i, (_, content) in enumerate(lines):
        lx = 42 if i in (4, 5, 6, 7) else 26
        line_svg.append(
            f'<text x="{lx}" y="{y}" font-family="{FONT_MONO}" font-size="11.2" class="tl" '
            f'style="animation-delay:{i * 0.14:.2f}s">{content.lstrip()}</text>'
        )
        y += 17 if i in (0, 2, 9) else 15.8

    # Mini telemetry radar on the right (x: 618..808)
    bars = [
        ("AI / ML", 0.90, t["accent"]),
        ("CYBER / SOC", 0.84, t["accent_2"]),
        ("BACKEND / PY", 0.86, t["success"]),
        ("IOT / EMBED", 0.72, t["warning"]),
    ]
    bar_svg = []
    by = 152
    for label, pct, color in bars:
        w = int(154 * pct)
        bar_svg.append(
            f'<text x="638" y="{by}" font-family="{FONT_MONO}" font-size="9.5" fill="{t["text_muted"]}">{label}</text>'
            f'<text x="792" y="{by}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{color}">{int(pct * 100)}%</text>'
            f'<rect x="638" y="{by + 4}" width="154" height="5" rx="2.5" fill="{t["surface_2"]}"/>'
            f'<rect x="638" y="{by + 4}" width="{w}" height="5" rx="2.5" fill="{color}" opacity="0.9"/>'
        )
        by += 22

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 256" width="100%" height="100%" role="img" aria-label="Suyash Shukla terminal profile">
  <defs>
    <clipPath id="termClip-{mode}">
      <rect x="1" y="1" width="828" height="254" rx="14"/>
    </clipPath>
    <style>
      .tl {{ opacity: 1; animation: linePulse 4.5s ease-in-out infinite; }}
      .cursor {{ animation: curBlink 1.1s steps(1) infinite; }}
      .sweep-hand {{ animation: radarSpin 5.5s linear infinite; transform-origin: 715px 96px; }}
      @keyframes linePulse {{
        0%, 100% {{ opacity: 0.92; }}
        50% {{ opacity: 1; }}
      }}
      @keyframes curBlink {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      @keyframes radarSpin {{
        from {{ transform: rotate(0deg); }}
        to {{ transform: rotate(360deg); }}
      }}
    </style>
  </defs>

  <g clip-path="url(#termClip-{mode})">
    <rect x="0" y="0" width="830" height="256" fill="{t["surface"]}"/>
    <!-- Title bar -->
    <rect x="0" y="0" width="830" height="36" fill="{t["term_bar"]}"/>
    <line x1="0" y1="36" x2="830" y2="36" stroke="{t["border"]}" stroke-width="1"/>
    <circle cx="22" cy="18" r="5.2" fill="{t["danger"]}" opacity="0.88"/>
    <circle cx="39" cy="18" r="5.2" fill="{t["warning"]}" opacity="0.88"/>
    <circle cx="56" cy="18" r="5.2" fill="{t["success"]}" opacity="0.88"/>
    <text x="415" y="22" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="{t["text_muted"]}">suyash@cyber-hex: ~/profile — zsh</text>
    <text x="808" y="22" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t["success"]}">● ONLINE</text>

    <!-- Terminal lines -->
    {"".join(line_svg)}
    <text x="26" y="{y + 2}" font-family="{FONT_MONO}" font-size="11.2" fill="{t["success"]}">$</text>
    <rect x="39" y="{y - 8}" width="7" height="12" rx="1" fill="{t["accent"]}" class="cursor"/>

    <!-- Vertical separator -->
    <line x1="618" y1="48" x2="618" y2="242" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="3 4"/>

    <!-- Right panel: mini SOC radar -->
    <text x="715" y="56" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.2" letter-spacing="1.4" fill="{t["text_muted"]}">DOMAIN SIGNAL</text>
    <circle cx="715" cy="96" r="32" fill="{t["bg_alt"]}" stroke="{t["border"]}" stroke-width="1"/>
    <circle cx="715" cy="96" r="21" fill="none" stroke="{t["border"]}" stroke-width="0.9" stroke-dasharray="3 3"/>
    <circle cx="715" cy="96" r="10" fill="none" stroke="{t["accent"]}" stroke-width="0.8" stroke-opacity="0.5"/>
    <line x1="683" y1="96" x2="747" y2="96" stroke="{t["border"]}" stroke-width="0.7"/>
    <line x1="715" y1="64" x2="715" y2="128" stroke="{t["border"]}" stroke-width="0.7"/>
    <g class="sweep-hand">
      <path d="M715 96 L715 64 A32 32 0 0 1 739 75 Z" fill="{t["accent"]}" opacity="0.22"/>
      <line x1="715" y1="96" x2="715" y2="64" stroke="{t["accent"]}" stroke-width="1.4"/>
    </g>
    <circle cx="728" cy="84" r="2.6" fill="{t["success"]}"/>
    <circle cx="702" cy="108" r="2.2" fill="{t["accent_2"]}"/>
    <circle cx="732" cy="106" r="2.0" fill="{t["warning"]}"/>
    <circle cx="715" cy="96" r="2.5" fill="{t["accent"]}"/>

    <!-- Signal bars -->
    {"".join(bar_svg)}
  </g>

  <rect x="1" y="1" width="828" height="254" rx="14" fill="none" stroke="{t["border"]}" stroke-width="1.2"/>
</svg>'''


# ---------------------------------------------------------------------------
# 4. Engineering Pillars Strip (830 x 124)
# ---------------------------------------------------------------------------

def build_domains(mode: str) -> str:
    t = THEMES[mode]
    pillars = [
        ("01", "AI &amp; Machine Learning", "Agents, NLP, Time-Series,", "Computer Vision &amp; Evals", t["accent"]),
        ("02", "Cybersecurity &amp; SOC", "Log Correlation, OWASP ZAP,", "Wireshark &amp; MITRE ATT&amp;CK", t["accent_2"]),
        ("03", "Hardware &amp; Control", "ESP32, Arduino, e-VTOL Sim,", "PLC, HMI, VFDs &amp; Sensors", t["warning"]),
        ("04", "Full-Stack &amp; FinTech", "FastAPI, React/TS, Backtesting,", "SQLite, Docker &amp; Render", t["success"]),
    ]
    cards = []
    cw = 196
    gap = 15
    for i, (num, title, l1, l2, color) in enumerate(pillars):
        x = i * (cw + gap)
        cards.append(
            f'<g transform="translate({x}, 0)">'
            f'<rect x="0.5" y="0.5" width="{cw - 1}" height="122" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<rect x="16" y="0.5" width="54" height="3" rx="1.5" fill="{color}"/>'
            f'<text x="16" y="29" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{color}">{num}</text>'
            f'<text x="{cw - 16}" y="29" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{t["text_muted"]}">● ACTIVE</text>'
            f'<text x="16" y="57" font-family="{FONT_DISPLAY}" font-size="14" font-weight="700" fill="{t["text"]}">{title}</text>'
            f'<text x="16" y="81" font-family="{FONT_DISPLAY}" font-size="11.2" fill="{t["text_sub"]}">{l1}</text>'
            f'<text x="16" y="98" font-family="{FONT_DISPLAY}" font-size="11.2" fill="{t["text_sub"]}">{l2}</text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 124" width="100%" height="100%" role="img" aria-label="Four engineering domains: AI and ML, Cybersecurity and SOC, Hardware and Control, Full-Stack and FinTech">
  {"".join(cards)}
</svg>'''


# ---------------------------------------------------------------------------
# 5. Flagship Project Bento Cards (406 x 186 each, 6 projects)
# ---------------------------------------------------------------------------

def _project_icon(kind: str, color: str) -> str:
    if kind == "shield":
        return (
            f'<path d="M12 2L20 5.5V11.5C20 16.5 16.6 20.6 12 22C7.4 20.6 4 16.5 4 11.5V5.5L12 2Z" '
            f'fill="none" stroke="{color}" stroke-width="1.8" stroke-linejoin="round"/>'
            f'<path d="M8.5 12L11 14.5L15.8 9.2" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    if kind == "candle":
        return (
            f'<line x1="7" y1="4" x2="7" y2="20" stroke="{color}" stroke-width="1.6"/>'
            f'<rect x="5" y="8" width="4" height="7" rx="1" fill="{color}"/>'
            f'<line x1="12.5" y1="6" x2="12.5" y2="19" stroke="{color}" stroke-width="1.6"/>'
            f'<rect x="10.5" y="9" width="4" height="6" rx="1" fill="none" stroke="{color}" stroke-width="1.5"/>'
            f'<line x1="18" y1="3" x2="18" y2="17" stroke="{color}" stroke-width="1.6"/>'
            f'<rect x="16" y="6" width="4" height="8" rx="1" fill="{color}"/>'
        )
    if kind == "doc":
        return (
            f'<path d="M6 3H14L19 8V20A1 1 0 0 1 18 21H6A1 1 0 0 1 5 20V4A1 1 0 0 1 6 3Z" fill="none" stroke="{color}" stroke-width="1.7"/>'
            f'<path d="M14 3V8H19" fill="none" stroke="{color}" stroke-width="1.6"/>'
            f'<line x1="8.5" y1="12" x2="15.5" y2="12" stroke="{color}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<line x1="8.5" y1="16" x2="13.5" y2="16" stroke="{color}" stroke-width="1.6" stroke-linecap="round"/>'
        )
    if kind == "screen":
        return (
            f'<rect x="3" y="4" width="13" height="10" rx="2" fill="none" stroke="{color}" stroke-width="1.7"/>'
            f'<rect x="14" y="10" width="7" height="10" rx="1.6" fill="none" stroke="{color}" stroke-width="1.7"/>'
            f'<line x1="7" y1="18" x2="11" y2="18" stroke="{color}" stroke-width="1.6" stroke-linecap="round"/>'
        )
    if kind == "plane":
        return (
            f'<path d="M12 3L15 11L21 15L19.5 17L13.8 14.5L12.8 19.5L15 21H9L11.2 19.5L10.2 14.5L4.5 17L3 15L9 11L12 3Z" '
            f'fill="none" stroke="{color}" stroke-width="1.6" stroke-linejoin="round"/>'
        )
    return (
        f'<circle cx="12" cy="12" r="8.5" fill="none" stroke="{color}" stroke-width="1.7"/>'
        f'<path d="M9 12H15M12 9V15" stroke="{color}" stroke-width="1.8" stroke-linecap="round"/>'
        f'<circle cx="16.5" cy="7.5" r="1.5" fill="{color}"/>'
    )


PROJECTS = [
    {
        "slug": "sentinel-ai",
        "eyebrow": "CYBERSECURITY · SOC",
        "title": "SentinelAI (Rakshak Core)",
        "desc1": "Autonomous SOC ingesting ~14,000 log events with",
        "desc2": "MITRE ATT&CK chains & validated LLM reconstruction.",
        "metric": "5-stage attack detection · AbuseIPDB SQLite cache",
        "tags": ["Python", "FastAPI", "React/TS"],
        "accent_key": "accent",
        "icon": "shield",
        "badge": "FLAGSHIP",
    },
    {
        "slug": "trustgraph",
        "eyebrow": "FINTECH AI · LIVE DEMO",
        "title": "India Candle AI (TrustGraph)",
        "desc1": "Market-intelligence platform combining time-series",
        "desc2": "ML, chronological validation & backtested signals.",
        "metric": "BUY / SELL / HOLD / NO-TRADE · Live on Render",
        "tags": ["Python", "Time-Series ML", "Render"],
        "accent_key": "success",
        "icon": "candle",
        "badge": "● LIVE",
    },
    {
        "slug": "autonomous-hacks",
        "eyebrow": "AGENTIC AI · HACKATHON",
        "title": "Doc Discrepancy Detector",
        "desc1": "Solo multi-agent OCR pipeline classifying documents,",
        "desc2": "comparing summaries & explaining alignment scores.",
        "metric": "Top 40 of 700 · Autonomous Hacks Agentic",
        "tags": ["Tesseract", "pdfplumber", "NLP"],
        "accent_key": "warning",
        "icon": "doc",
        "badge": "TOP 40/700",
    },
    {
        "slug": "phantom-droid",
        "eyebrow": "CYBERSECURITY · LIVE DEMO",
        "title": "Phantom-Droid Screen Share",
        "desc1": "Real-time paired-device screen-sharing security",
        "desc2": "prototype engineered and deployed for live demos.",
        "metric": "Paired-device streaming · Live on Render",
        "tags": ["Python", "Networking", "Render"],
        "accent_key": "accent_2",
        "icon": "screen",
        "badge": "● LIVE",
    },
    {
        "slug": "vtol-sim",
        "eyebrow": "AEROSPACE · SIMULATION",
        "title": "Tail-Sitting e-VTOL UAV",
        "desc1": "Python flight dynamics with closed-loop control,",
        "desc2": "FSM mission manager & wind disturbance modeling.",
        "metric": "CSV / XFL flight logging · BSERC Internship",
        "tags": ["Python", "Control", "Physics"],
        "accent_key": "accent",
        "icon": "plane",
        "badge": "FEATURED",
    },
    {
        "slug": "aerostrike-chess",
        "eyebrow": "GAMES & AI · WEB BUILDS",
        "title": "AeroStrike & ChessMind AI",
        "desc1": "Custom Pinball v9 arcade engine (Pygbag web) and",
        "desc2": "ChessMind AI engine embedded inside my portfolio.",
        "metric": "Playable directly in browser · Portfolio Repo",
        "tags": ["Python", "Pygbag", "Game AI"],
        "accent_key": "accent_2",
        "icon": "game",
        "badge": "PLAYABLE",
    },
]


def build_project_card(proj: dict, mode: str) -> str:
    t = THEMES[mode]
    accent = t[proj["accent_key"]]
    slug = proj["slug"]

    tag_svg = []
    tx = 20
    for tag in proj["tags"]:
        tw = max(56, len(tag) * 6.8 + 18)
        tag_svg.append(
            f'<g transform="translate({tx}, 144)">'
            f'<rect width="{tw:.0f}" height="22" rx="6" fill="{t["pill_bg"]}" stroke="{t["border"]}" stroke-width="0.9"/>'
            f'<text x="{tw / 2:.1f}" y="14.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" fill="{t["text_sub"]}">{esc(tag)}</text>'
            f'</g>'
        )
        tx += int(tw) + 7

    badge_w = max(68, len(proj["badge"]) * 7.2 + 22)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 406 186" width="100%" height="100%" role="img" aria-label="{esc(proj["title"])}">
  <defs>
    <linearGradient id="pc-{slug}-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["card_top"]}"/>
      <stop offset="100%" stop-color="{t["card_bot"]}"/>
    </linearGradient>
    <radialGradient id="pg-{slug}-{mode}" cx="92%" cy="8%" r="55%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="pclip-{slug}-{mode}">
      <rect x="1" y="1" width="404" height="184" rx="14"/>
    </clipPath>
    <style>
      .ping-{slug} {{ animation: pPulse 2.8s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
      @keyframes pPulse {{
        0%, 100% {{ opacity: 0.7; transform: scale(1); }}
        50% {{ opacity: 1; transform: scale(1.12); }}
      }}
    </style>
  </defs>

  <g clip-path="url(#pclip-{slug}-{mode})">
    <rect x="0" y="0" width="406" height="186" fill="url(#pc-{slug}-{mode})"/>
    <rect x="0" y="0" width="406" height="186" fill="url(#pg-{slug}-{mode})"/>
    <rect x="0" y="0" width="406" height="3" fill="{accent}" opacity="0.88"/>

    <!-- Icon box -->
    <rect x="20" y="18" width="38" height="38" rx="10" fill="{t["badge_bg"]}" stroke="{t["border_hi"]}" stroke-width="1"/>
    <g transform="translate(27, 25)">{_project_icon(proj["icon"], accent)}</g>

    <!-- Eyebrow -->
    <text x="70" y="34" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.9" fill="{accent}">{esc(proj["eyebrow"])}</text>
    <!-- Title -->
    <text x="70" y="53" font-family="{FONT_DISPLAY}" font-size="16" font-weight="700" fill="{t["text"]}">{esc(proj["title"])}</text>

    <!-- Top-right badge -->
    <rect x="{386 - badge_w:.0f}" y="16" width="{badge_w:.0f}" height="20" rx="10" fill="{t["bg_alt"]}" stroke="{accent}" stroke-width="0.9" stroke-opacity="0.7"/>
    <text x="{386 - badge_w / 2:.1f}" y="29.4" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.7" font-weight="700" letter-spacing="0.5" fill="{accent}">{esc(proj["badge"])}</text>

    <!-- Description -->
    <text x="20" y="84" font-family="{FONT_DISPLAY}" font-size="12.2" fill="{t["text_sub"]}">{esc(proj["desc1"])}</text>
    <text x="20" y="101" font-family="{FONT_DISPLAY}" font-size="12.2" fill="{t["text_sub"]}">{esc(proj["desc2"])}</text>

    <!-- Metric line -->
    <line x1="20" y1="114" x2="386" y2="114" stroke="{t["border"]}" stroke-width="0.8" stroke-dasharray="3 3"/>
    <circle cx="24" cy="129" r="3" fill="{accent}" class="ping-{slug}"/>
    <text x="34" y="132.5" font-family="{FONT_MONO}" font-size="9.9" font-weight="500" fill="{t["text"]}">{esc(proj["metric"])}</text>

    <!-- Tags -->
    {"".join(tag_svg)}

    <!-- Corner arrow -->
    <text x="386" y="160" text-anchor="end" font-family="{FONT_MONO}" font-size="14" font-weight="700" fill="{accent}">↗</text>
  </g>

  <rect x="1" y="1" width="404" height="184" rx="14" fill="none" stroke="{t["border"]}" stroke-width="1.2"/>
</svg>'''


# ---------------------------------------------------------------------------
# 6. Animated Constellation Wave Footer (830 x 98)
# ---------------------------------------------------------------------------

def build_footer(mode: str) -> str:
    t = THEMES[mode]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 98" width="100%" height="100%" role="img" aria-label="Footer banner">
  <defs>
    <linearGradient id="fw1-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.24"/>
      <stop offset="50%" stop-color="{t["accent_2"]}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0.24"/>
    </linearGradient>
    <linearGradient id="fw2-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["accent_2"]}" stop-opacity="0.16"/>
      <stop offset="50%" stop-color="{t["accent"]}" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="{t["accent_2"]}" stop-opacity="0.16"/>
    </linearGradient>
    <clipPath id="fclip-{mode}">
      <rect x="1" y="1" width="828" height="96" rx="14"/>
    </clipPath>
    <style>
      .wave-a {{ animation: waveSlide 12s ease-in-out infinite; }}
      .wave-b {{ animation: waveSlideR 16s ease-in-out infinite; }}
      @keyframes waveSlide {{
        0%, 100% {{ transform: translateX(0px); }}
        50% {{ transform: translateX(-28px); }}
      }}
      @keyframes waveSlideR {{
        0%, 100% {{ transform: translateX(-22px); }}
        50% {{ transform: translateX(10px); }}
      }}
    </style>
  </defs>

  <g clip-path="url(#fclip-{mode})">
    <rect x="0" y="0" width="830" height="98" fill="{t["bg_alt"]}"/>
    <path class="wave-a" d="M-40 68 C 120 38, 260 92, 420 62 C 580 32, 720 86, 900 54 L900 110 L-40 110 Z" fill="url(#fw1-{mode})"/>
    <path class="wave-b" d="M-40 76 C 140 94, 300 44, 460 72 C 620 96, 760 48, 900 68 L900 110 L-40 110 Z" fill="url(#fw2-{mode})"/>
    <text x="415" y="42" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="14.5" font-weight="600" fill="{t["text"]}">Let&#39;s build something resilient, intelligent, and hard to break.</text>
    <text x="415" y="64" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.2" letter-spacing="0.8" fill="{t["text_muted"]}">CYBERSECURITY  ·  ARTIFICIAL INTELLIGENCE  ·  EMBEDDED SYSTEMS  ·  BENGALURU</text>
  </g>

  <rect x="1" y="1" width="828" height="96" rx="14" fill="none" stroke="{t["border"]}" stroke-width="1.1"/>
</svg>'''


def main() -> None:
    for mode in ("dark", "light"):
        write_svg(ASSETS / f"hero-{mode}.svg", build_hero(mode))
        write_svg(ASSETS / f"divider-{mode}.svg", build_divider(mode))
        write_svg(ASSETS / f"terminal-{mode}.svg", build_terminal(mode))
        write_svg(ASSETS / f"domains-{mode}.svg", build_domains(mode))
        write_svg(ASSETS / f"footer-{mode}.svg", build_footer(mode))
        for proj in PROJECTS:
            write_svg(PROJECTS_DIR / f"{proj['slug']}-{mode}.svg", build_project_card(proj, mode))
    print(f"Generated {5 * 2 + len(PROJECTS) * 2} SVG assets into {ASSETS}")


if __name__ == "__main__":
    main()
