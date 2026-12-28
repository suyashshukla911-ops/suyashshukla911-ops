"""Generate v2 upgraded SVGs: portrait hero, animated Ghibli lab HUD, achievements,
visual experience circuit timeline, cinematic oscilloscope footer, and 3 CTA cards.
All pure SVG + CSS keyframes + base64 JPEG (zero JS, zero external URLs, 100% Camo-safe).
"""

from __future__ import annotations

import base64
import html
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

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
        "orb_opacity": "0.24",
        "badge_bg": "#0D1A24",
        "pill_bg": "#111A26",
        "card_top": "#121C2A",
        "card_bot": "#0C121B",
        "node_line": "#59E6FF",
        "node_line_op": "0.18",
        "scan_op": "0.09",
        "vignette": "#070A0F",
        "hud_bg": "#070A0F",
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
        "card_top": "#FFFFFF",
        "card_bot": "#F6EFE3",
        "node_line": "#167F88",
        "node_line_op": "0.16",
        "scan_op": "0.07",
        "vignette": "#231B12",
        "hud_bg": "#FBF6EE",
    },
}


def esc(val: str) -> str:
    return html.escape(val, quote=True)


def write_svg(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n", encoding="utf-8")


def b64_jpeg(path: Path) -> str:
    return "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


# ---------------------------------------------------------------------------
# 1. Upgraded Hero Banner with Circular Ghibli Portrait (830 x 272)
# ---------------------------------------------------------------------------

def build_hero_v2(mode: str, avatar_uri: str) -> str:
    t = THEMES[mode]
    nodes = [
        (540, 48, 2.8, t["accent"], 0.0),
        (612, 34, 2.2, t["accent_2"], 0.7),
        (686, 44, 2.4, t["accent"], 1.3),
        (764, 42, 2.2, t["accent_2"], 0.4),
        (798, 98, 2.8, t["accent"], 1.9),
        (780, 178, 2.2, t["accent_2"], 1.7),
        (742, 232, 2.4, t["accent_2"], 0.6),
        (596, 186, 2.2, t["accent"], 0.3),
        (518, 214, 2.0, t["accent_2"], 1.4),
        (468, 72, 1.8, t["accent"], 2.0),
        (88, 228, 1.8, t["accent"], 0.5),
        (164, 248, 1.6, t["accent_2"], 1.2),
        (42, 174, 1.6, t["accent_2"], 2.2),
    ]
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8),
        (0, 9), (0, 7), (10, 11), (10, 12),
    ]
    edge_svg = [
        f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" '
        f'stroke="{t["node_line"]}" stroke-width="1" stroke-opacity="{t["node_line_op"]}"/>'
        for a, b in edges
    ]
    node_svg = []
    for i, (x, y, r, color, delay) in enumerate(nodes):
        cls = "node-a" if i % 2 == 0 else "node-b"
        node_svg.append(
            f'<g class="{cls}" style="animation-delay:{delay:.2f}s">'
            f'<circle cx="{x}" cy="{y}" r="{r * 2.4:.1f}" fill="{color}" opacity="0.16"/>'
            f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{color}" opacity="0.92"/>'
            f'</g>'
        )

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
    <radialGradient id="orbCyan-{mode}" cx="83%" cy="46%" r="44%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{t["orb_opacity"]}"/>
      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbViolet-{mode}" cx="20%" cy="88%" r="46%">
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
    <linearGradient id="ringGrad-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["accent"]}"/>
      <stop offset="100%" stop-color="{t["accent_2"]}"/>
    </linearGradient>
    <pattern id="grid-{mode}" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t["border"]}" stroke-width="0.6" stroke-opacity="{t["grid_opacity"]}"/>
    </pattern>
    <clipPath id="cardClip-{mode}">
      <rect x="1" y="1" width="828" height="270" rx="16"/>
    </clipPath>
    <clipPath id="avatarClip-{mode}">
      <circle cx="696" cy="122" r="56"/>
    </clipPath>
    <style>
      .pulse-dot {{ animation: pulseDot 2.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
      .node-a {{ animation: driftA 6.5s ease-in-out infinite; }}
      .node-b {{ animation: driftB 7.8s ease-in-out infinite; }}
      .ring-cw {{ animation: spinCW 26s linear infinite; transform-origin: 696px 122px; }}
      .ring-ccw {{ animation: spinCCW 19s linear infinite; transform-origin: 696px 122px; }}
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
      @keyframes spinCW {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes spinCCW {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
      @keyframes beamSlide {{ 0% {{ transform: translateX(-320px); }} 100% {{ transform: translateX(860px); }} }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes roleCycle1 {{ 0%, 20% {{ opacity: 1; }} 24%, 96% {{ opacity: 0; }} 100% {{ opacity: 1; }} }}
      @keyframes roleCycle2 {{ 0%, 24% {{ opacity: 0; }} 28%, 45% {{ opacity: 1; }} 49%, 100% {{ opacity: 0; }} }}
      @keyframes roleCycle3 {{ 0%, 49% {{ opacity: 0; }} 53%, 70% {{ opacity: 1; }} 74%, 100% {{ opacity: 0; }} }}
      @keyframes roleCycle4 {{ 0%, 74% {{ opacity: 0; }} 78%, 95% {{ opacity: 1; }} 99%, 100% {{ opacity: 0; }} }}
    </style>
  </defs>

  <g clip-path="url(#cardClip-{mode})">
    <rect x="0" y="0" width="830" height="272" fill="url(#bgGrad-{mode})"/>
    <rect x="0" y="0" width="830" height="272" fill="url(#grid-{mode})"/>
    <rect x="0" y="0" width="830" height="272" fill="url(#orbCyan-{mode})"/>
    <rect x="0" y="0" width="830" height="272" fill="url(#orbViolet-{mode})"/>

    <g>{"".join(edge_svg)}</g>
    <g>{"".join(node_svg)}</g>

    <!-- Orbital portrait badge -->
    <g>
      <circle class="ring-cw" cx="696" cy="122" r="72" fill="none" stroke="{t["accent"]}" stroke-width="1.1" stroke-dasharray="12 10 2 10" stroke-opacity="0.48"/>
      <circle class="ring-ccw" cx="696" cy="122" r="64" fill="none" stroke="{t["accent_2"]}" stroke-width="1.2" stroke-dasharray="22 10" stroke-opacity="0.52"/>
      <circle cx="696" cy="122" r="59" fill="{t["surface"]}" stroke="url(#ringGrad-{mode})" stroke-width="2.5"/>
      <g clip-path="url(#avatarClip-{mode})">
        <image href="{avatar_uri}" x="638" y="64" width="116" height="116" preserveAspectRatio="xMidYMid slice"/>
      </g>
      <!-- Online status badge -->
      <circle cx="737" cy="162" r="10.5" fill="{t["bg"]}"/>
      <circle cx="737" cy="162" r="6.5" fill="{t["success"]}"/>
      <circle cx="737" cy="162" r="6.5" fill="{t["success"]}" class="pulse-dot"/>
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

    <text x="38" y="176" font-family="{FONT_DISPLAY}" font-size="13.5" fill="{t["text_sub"]}">From edge sensors &amp; e-VTOL control to autonomous SOC pipelines.</text>

    {"".join(pill_parts)}

    <text x="792" y="250" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.2" fill="{t["text_muted"]}">PORTFOLIO · GITHUB · BENGALURU</text>

    <rect x="0" y="268" width="830" height="4" fill="{t["surface_2"]}"/>
    <rect class="beam" x="0" y="268" width="280" height="4" rx="2" fill="url(#barGrad-{mode})"/>
  </g>

  <rect x="1" y="1" width="828" height="270" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1.2"/>
</svg>'''


# ---------------------------------------------------------------------------
# 2. Animated "Inside the Lab" Workshop Scene (830 x 476)
#    Clean Gemini-free crop with live oscilloscope trace, blinking PCB LEDs,
#    coffee steam plumes, soldering tip spark & sunlit bokeh dust motes!
# ---------------------------------------------------------------------------

def build_workshop(mode: str, workshop_uri: str) -> str:
    t = THEMES[mode]

    # Exact pixel-mapped coordinates from zoom crops onto 830x476 viewport
    leds = [
        (286.6, 414.4, "#FFEE58", "0.0s", "1.7s"),  # Yellow LED
        (294.9, 416.6, "#69F0AE", "0.35s", "1.4s"), # Mint/Green LED
        (302.7, 419.2, "#FFAB40", "0.7s", "2.1s"),  # Amber/Orange LED
        (310.6, 421.0, "#FF6090", "1.05s", "1.6s"), # Pink/Red LED
        (329.4, 422.7, "#40E0FF", "0.2s", "1.9s"),  # Cyan/Blue LED
    ]
    led_svg = "".join(
        f'<g class="led" style="animation-duration:{dur};animation-delay:{delay}">'
        f'<circle cx="{cx}" cy="{cy}" r="9" fill="{col}" opacity="0.28"/>'
        f'<circle cx="{cx}" cy="{cy}" r="3.4" fill="{col}" opacity="0.95"/>'
        f'</g>'
        for cx, cy, col, delay, dur in leds
    )

    motes = [
        (430, 88, 2.2, "0s", "6.2s"),
        (486, 134, 1.8, "1.1s", "5.5s"),
        (536, 74, 2.5, "2.0s", "7.1s"),
        (588, 120, 1.9, "0.6s", "5.8s"),
        (642, 62, 2.1, "1.8s", "6.6s"),
        (676, 146, 2.0, "2.7s", "6.0s"),
        (456, 178, 1.6, "0.9s", "5.2s"),
        (610, 186, 1.8, "1.4s", "6.9s"),
    ]
    mote_svg = "".join(
        f'<circle class="mote" cx="{x}" cy="{y}" r="{r}" fill="#FFF8D6" '
        f'style="animation-delay:{delay};animation-duration:{dur}"/>'
        for x, y, r, delay, dur in motes
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 476" width="100%" height="100%" role="img" aria-label="Suyash Shukla — Inside the Lab animated workshop">
  <defs>
    <clipPath id="wsClip-{mode}">
      <rect x="1" y="1" width="828" height="474" rx="16"/>
    </clipPath>
    <clipPath id="oscClip-{mode}">
      <rect x="280" y="247" width="44" height="39" rx="3"/>
    </clipPath>
    <linearGradient id="wsTopFade-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#070A0F" stop-opacity="0.62"/>
      <stop offset="100%" stop-color="#070A0F" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="wsBotFade-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#070A0F" stop-opacity="0"/>
      <stop offset="62%" stop-color="#070A0F" stop-opacity="0.48"/>
      <stop offset="100%" stop-color="#070A0F" stop-opacity="0.86"/>
    </linearGradient>
    <linearGradient id="crtGlow-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#59E6FF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#59E6FF" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#59E6FF" stop-opacity="0"/>
    </linearGradient>
    <style>
      .led {{ animation: ledBlink 1.8s ease-in-out infinite; }}
      .osc-wave {{ stroke-dasharray: 96; stroke-dashoffset: 0; animation: oscRun 2.2s linear infinite; }}
      .steam1 {{ animation: steamRise 4.6s ease-in-out infinite; }}
      .steam2 {{ animation: steamRise 5.4s ease-in-out 1.4s infinite; }}
      .steam3 {{ animation: steamRise 4.9s ease-in-out 2.6s infinite; }}
      .mote {{ opacity: 0.25; animation: moteFloat 6s ease-in-out infinite; }}
      .tip-spark {{ animation: sparkPulse 2.6s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
      .crt-scan {{ animation: crtSweep 4.8s linear infinite; }}
      .live-dot {{ animation: livePulse 2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
      @keyframes ledBlink {{
        0%, 100% {{ opacity: 0.25; }}
        45%, 60% {{ opacity: 1; }}
      }}
      @keyframes oscRun {{
        from {{ stroke-dashoffset: 96; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      @keyframes steamRise {{
        0% {{ transform: translate(0px, 6px); opacity: 0; }}
        25% {{ opacity: 0.55; }}
        65% {{ transform: translate(-4px, -16px); opacity: 0.35; }}
        100% {{ transform: translate(3px, -34px); opacity: 0; }}
      }}
      @keyframes moteFloat {{
        0%, 100% {{ transform: translate(0px, 0px); opacity: 0.18; }}
        50% {{ transform: translate(5px, -10px); opacity: 0.85; }}
      }}
      @keyframes sparkPulse {{
        0%, 70%, 100% {{ transform: scale(0.7); opacity: 0.18; }}
        82% {{ transform: scale(1.65); opacity: 0.9; }}
      }}
      @keyframes crtSweep {{
        0% {{ transform: translateY(-28px); }}
        100% {{ transform: translateY(105px); }}
      }}
      @keyframes livePulse {{
        0%, 100% {{ transform: scale(1); opacity: 0.9; }}
        50% {{ transform: scale(2.0); opacity: 0.15; }}
      }}
    </style>
  </defs>

  <g clip-path="url(#wsClip-{mode})">
    <!-- Clean Gemini-free Ghibli workshop illustration -->
    <image href="{workshop_uri}" x="0" y="0" width="830" height="476" preserveAspectRatio="xMidYMid slice"/>

    <!-- Subtle top & bottom HUD vignettes -->
    <rect x="0" y="0" width="830" height="62" fill="url(#wsTopFade-{mode})"/>
    <rect x="0" y="388" width="830" height="88" fill="url(#wsBotFade-{mode})"/>

    <!-- Live animated green trace on oscilloscope CRT -->
    <g clip-path="url(#oscClip-{mode})">
      <path class="osc-wave"
            d="M279 266 Q285 253, 291 266 T303 266 T315 266 T327 266"
            fill="none" stroke="#7CFF9B" stroke-width="1.8" stroke-linecap="round" opacity="0.9"/>
      <path d="M279 266 Q285 253, 291 266 T303 266 T315 266 T327 266"
            fill="none" stroke="#7CFF9B" stroke-width="4.2" opacity="0.16"/>
    </g>

    <!-- 5 staggered blinking PCB LEDs -->
    {led_svg}

    <!-- Subtle soldering tip warm glow -->
    <circle cx="330" cy="402" r="7" fill="#FFE082" class="tip-spark"/>
    <circle cx="330" cy="402" r="2.1" fill="#FFFFFF" opacity="0.85"/>

    <!-- Coffee mug rising steam curls -->
    <g fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round">
      <path class="steam1" d="M629 384 C624 370, 635 360, 630 346"/>
      <path class="steam2" d="M638 386 C644 371, 633 358, 640 344"/>
      <path class="steam3" d="M647 384 C643 372, 652 361, 647 350"/>
    </g>

    <!-- Right CRT flowchart subtle scan bar -->
    <g clip-path="url(#wsClip-{mode})" opacity="0.72">
      <rect x="708" y="216" width="96" height="20" fill="url(#crtGlow-{mode})" class="crt-scan"/>
    </g>

    <!-- Sunlit window floating dust motes -->
    {mote_svg}

    <!-- Minimal HUD corner brackets -->
    <g fill="none" stroke="{t["accent"]}" stroke-width="1.8" opacity="0.82">
      <path d="M16 32 V16 H32"/>
      <path d="M798 16 H814 V32"/>
      <path d="M16 444 V460 H32"/>
      <path d="M798 460 H814 V444"/>
    </g>

    <!-- Top-left live HUD pill -->
    <g transform="translate(24, 22)">
      <rect width="234" height="24" rx="12" fill="#070A0F" fill-opacity="0.74" stroke="#59E6FF" stroke-opacity="0.45" stroke-width="0.9"/>
      <circle cx="14" cy="12" r="3.4" fill="#59D68A"/>
      <circle cx="14" cy="12" r="3.4" fill="#59D68A" class="live-dot"/>
      <text x="25" y="15.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.7" fill="#F5F8FC">LAB://BENGALURU · ONLINE</text>
    </g>

    <!-- Top-right telemetry badge -->
    <g transform="translate(604, 22)">
      <rect width="202" height="24" rx="12" fill="#070A0F" fill-opacity="0.74" stroke="#A695FF" stroke-opacity="0.42" stroke-width="0.9"/>
      <text x="101" y="15.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.2" letter-spacing="0.6" fill="#E3ECF5">PCB: ACTIVE · OSC: 60Hz · HOT</text>
    </g>

    <!-- Bottom caption bar -->
    <text x="38" y="440" font-family="{FONT_DISPLAY}" font-size="15.5" font-weight="700" fill="#FFFFFF">Hardware meets Code meets Security</text>
    <text x="38" y="456" font-family="{FONT_MONO}" font-size="9.6" letter-spacing="0.55" fill="#C9D6E5">SOLDERING ESP32 BOARDS BY DAY · ARCHITECTING AUTONOMOUS SOC &amp; AI AGENTS BY NIGHT</text>
    <text x="792" y="454" text-anchor="end" font-family="{FONT_MONO}" font-size="9.4" fill="#59E6FF">LIVE WORKBENCH ▸</text>
  </g>

  <rect x="1" y="1" width="828" height="474" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1.3"/>
</svg>'''


# ---------------------------------------------------------------------------
# 3. Achievement Trophy Shelf (830 x 114)
# ---------------------------------------------------------------------------

def build_achievements(mode: str) -> str:
    t = THEMES[mode]
    items = [
        ("TOP 40 / 700", "Autonomous Hacks", "Solo Agentic AI Build", t["warning"], "trophy"),
        ("TECH LEAD", "Cyber HEX", "Cybersecurity Community", t["accent"], "shield"),
        ("LOGISTICS HEAD", "IEEE RAS", "Robotics & Automation", t["accent_2"], "hex"),
        ("NATIONAL AWARD", "Video Editing", "Creative & Production", t["success"], "star"),
    ]

    def icon(kind: str, col: str) -> str:
        if kind == "trophy":
            return (
                f'<path d="M8 5H16V9C16 11.2 14.2 13 12 13C9.8 13 8 11.2 8 9V5Z" fill="none" stroke="{col}" stroke-width="1.6"/>'
                f'<path d="M8 7H6C6 9 6.8 10 8 10M16 7H18C18 9 17.2 10 16 10M12 13V16M9 18H15" fill="none" stroke="{col}" stroke-width="1.5" stroke-linecap="round"/>'
            )
        if kind == "shield":
            return (
                f'<path d="M12 4L18 6.5V11C18 14.6 15.4 17.6 12 19C8.6 17.6 6 14.6 6 11V6.5L12 4Z" fill="none" stroke="{col}" stroke-width="1.6"/>'
                f'<path d="M9.5 11.5L11.2 13.2L14.8 9.6" fill="none" stroke="{col}" stroke-width="1.6" stroke-linecap="round"/>'
            )
        if kind == "hex":
            return (
                f'<polygon points="12,4 19,8 19,16 12,20 5,16 5,8" fill="none" stroke="{col}" stroke-width="1.6"/>'
                f'<circle cx="12" cy="12" r="2.8" fill="{col}"/>'
            )
        return (
            f'<polygon points="12,4 14.3,9 19.6,9.6 15.6,13.2 16.8,18.5 12,15.7 7.2,18.5 8.4,13.2 4.4,9.6 9.7,9" '
            f'fill="none" stroke="{col}" stroke-width="1.5" stroke-linejoin="round"/>'
        )

    cards = []
    cw = 197
    gap = 14
    for i, (tag, title, sub, col, kind) in enumerate(items):
        x = i * (cw + gap)
        cards.append(
            f'<g transform="translate({x}, 0)">'
            f'<rect x="0.5" y="0.5" width="{cw - 1}" height="112" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<rect x="0.5" y="0.5" width="{cw - 1}" height="3" rx="1.5" fill="{col}" opacity="0.88"/>'
            f'<rect x="14" y="16" width="32" height="32" rx="9" fill="{t["badge_bg"]}" stroke="{col}" stroke-opacity="0.5" stroke-width="0.9"/>'
            f'<g transform="translate(18, 20)">{icon(kind, col)}</g>'
            f'<text x="56" y="29" font-family="{FONT_MONO}" font-size="8.7" font-weight="700" letter-spacing="0.6" fill="{col}">{esc(tag)}</text>'
            f'<text x="56" y="45" font-family="{FONT_DISPLAY}" font-size="13.5" font-weight="700" fill="{t["text"]}">{esc(title)}</text>'
            f'<line x1="14" y1="66" x2="{cw - 14}" y2="66" stroke="{t["border"]}" stroke-width="0.7" stroke-dasharray="3 3"/>'
            f'<text x="14" y="88" font-family="{FONT_DISPLAY}" font-size="11.2" fill="{t["text_sub"]}">{esc(sub)}</text>'
            f'<circle cx="{cw - 18}" cy="84" r="3" fill="{col}" opacity="0.85"/>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 114" width="100%" height="100%" role="img" aria-label="Achievements and leadership highlights">
  {"".join(cards)}
</svg>'''


# ---------------------------------------------------------------------------
# 4. Visual Engineering Journey Circuit Map (830 x 162)
# ---------------------------------------------------------------------------

def build_experience_map(mode: str) -> str:
    t = THEMES[mode]
    stops = [
        (106, "2025 · Q2", "Industrial", "Lohia Corp", "PLC · HMI · VFDs", t["warning"], False),
        (312, "2025 · Q4", "Cyber &amp; ML", "Redynox · BSERC", "SOC · Future · e-VTOL", t["accent_2"], False),
        (518, "2026 · Q1–Q2", "Space &amp; IoT", "ISL · YHills · Apex", "CanSat · Android · ML", t["accent"], False),
        (724, "2026 · NOW", "AI &amp; Cyber", "Thaejus Aerodyne", "Docker · AI · Security", t["success"], True),
    ]

    stop_svg = []
    for cx, period, phase, org, detail, col, is_now in stops:
        pulse = f'<circle cx="{cx}" cy="64" r="10" fill="{col}" class="now-pulse"/>' if is_now else ""
        badge = (
            f'<rect x="{cx - 34}" y="27" width="68" height="16" rx="8" fill="{t["badge_bg"]}" stroke="{col}" stroke-width="0.9"/>'
            f'<text x="{cx}" y="38.2" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.1" font-weight="700" fill="{col}">● ACTIVE</text>'
            if is_now
            else f'<text x="{cx}" y="38" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" fill="{t["text_muted"]}">{period}</text>'
        )
        stop_svg.append(
            f'<g>'
            f'{badge}'
            f'{pulse}'
            f'<circle cx="{cx}" cy="64" r="9.5" fill="{t["surface"]}" stroke="{col}" stroke-width="2.2"/>'
            f'<circle cx="{cx}" cy="64" r="4" fill="{col}"/>'
            f'<text x="{cx}" y="92" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="600" fill="{col}">{phase}</text>'
            f'<text x="{cx}" y="112" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="13.5" font-weight="700" fill="{t["text"]}">{esc(org)}</text>'
            f'<text x="{cx}" y="130" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" fill="{t["text_sub"]}">{esc(detail)}</text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 162" width="100%" height="100%" role="img" aria-label="Engineering journey across 11 internships and roles">
  <defs>
    <linearGradient id="track-{mode}" gradientUnits="userSpaceOnUse" x1="106" y1="64" x2="724" y2="64">
      <stop offset="0%" stop-color="{t["warning"]}"/>
      <stop offset="35%" stop-color="{t["accent_2"]}"/>
      <stop offset="70%" stop-color="{t["accent"]}"/>
      <stop offset="100%" stop-color="{t["success"]}"/>
    </linearGradient>
    <style>
      .now-pulse {{ animation: np 2.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
      .photon {{ animation: travel 5.2s linear infinite; }}
      @keyframes np {{ 0%, 100% {{ transform: scale(1); opacity: 0.4; }} 50% {{ transform: scale(2.0); opacity: 0; }} }}
      @keyframes travel {{ 0% {{ transform: translateX(0px); opacity: 0; }} 8% {{ opacity: 1; }} 92% {{ opacity: 1; }} 100% {{ transform: translateX(618px); opacity: 0; }} }}
    </style>
  </defs>

  <rect x="1" y="1" width="828" height="160" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2"/>
  <text x="22" y="20" font-family="{FONT_MONO}" font-size="9.2" font-weight="700" letter-spacing="1.0" fill="{t["text_muted"]}">&gt;_ MISSION ARC · 11 INTERNSHIPS &amp; ROLES</text>
  <text x="808" y="20" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{t["accent"]}">2025 → 2026</text>

  <!-- Circuit track -->
  <rect x="106" y="62.2" width="618" height="3.6" rx="1.8" fill="url(#track-{mode})" opacity="0.72"/>
  <circle cx="106" cy="64" r="4.2" fill="{t["accent"]}" stroke="#FFFFFF" stroke-width="1.2" class="photon"/>

  {"".join(stop_svg)}

  <line x1="22" y1="142" x2="808" y2="142" stroke="{t["border"]}" stroke-width="0.6" opacity="0.5"/>
  <text x="415" y="153" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" fill="{t["text_muted"]}">Expand the timeline below for full dates, organizations &amp; technical focus</text>
</svg>'''


# ---------------------------------------------------------------------------
# 5. Cinematic Signal Horizon Footer (830 x 226)
#    Replaces the plain 2-wave box from screenshot #2!
# ---------------------------------------------------------------------------

def build_footer_v2(mode: str) -> str:
    t = THEMES[mode]

    # Perspective grid lines radiating from vanishing point (415, 118)
    grid_lines = []
    for k in range(-6, 7):
        bx = 415 + k * 84
        grid_lines.append(
            f'<line x1="415" y1="128" x2="{bx}" y2="226" stroke="{t["accent"]}" stroke-width="0.7" stroke-opacity="0.16"/>'
        )
    for hy, op in [(144, 0.10), (160, 0.13), (178, 0.16), (199, 0.20), (218, 0.24)]:
        grid_lines.append(
            f'<line x1="0" y1="{hy}" x2="830" y2="{hy}" stroke="{t["accent"]}" stroke-width="0.7" stroke-opacity="{op}"/>'
        )

    stars = [
        (58, 32, 1.4, "0s"), (132, 64, 1.8, "0.8s"), (204, 24, 1.3, "1.5s"),
        (288, 52, 1.6, "0.3s"), (358, 22, 1.2, "2.1s"), (492, 26, 1.5, "1.1s"),
        (566, 54, 1.7, "0.5s"), (644, 28, 1.3, "1.9s"), (718, 60, 1.9, "0.2s"),
        (782, 34, 1.4, "1.4s"), (96, 98, 1.3, "2.4s"), (750, 96, 1.4, "0.9s"),
    ]
    star_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{t["accent"] if i % 2 == 0 else t["accent_2"]}" '
        f'class="tw" style="animation-delay:{d}"/>'
        for i, (x, y, r, d) in enumerate(stars)
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 830 226" width="100%" height="100%" role="img" aria-label="Closing signal banner — Let's build together">
  <defs>
    <linearGradient id="fbg-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t["bg"]}"/>
      <stop offset="56%" stop-color="{t["surface"]}"/>
      <stop offset="100%" stop-color="{t["bg"]}"/>
    </linearGradient>
    <radialGradient id="fhalo-{mode}" cx="50%" cy="56%" r="52%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{0.22 if mode == 'dark' else 0.14}"/>
      <stop offset="55%" stop-color="{t["accent_2"]}" stop-opacity="{0.10 if mode == 'dark' else 0.08}"/>
      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ftext-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["text"]}"/>
      <stop offset="48%" stop-color="{t["accent"]}"/>
      <stop offset="100%" stop-color="{t["accent_2"]}"/>
    </linearGradient>
    <linearGradient id="faur1-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.06"/>
      <stop offset="35%" stop-color="{t["accent"]}" stop-opacity="0.28"/>
      <stop offset="68%" stop-color="{t["accent_2"]}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{t["accent_2"]}" stop-opacity="0.06"/>
    </linearGradient>
    <linearGradient id="ftrace-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.1"/>
      <stop offset="30%" stop-color="{t["accent"]}"/>
      <stop offset="52%" stop-color="{t["success"]}"/>
      <stop offset="75%" stop-color="{t["accent_2"]}"/>
      <stop offset="100%" stop-color="{t["accent_2"]}" stop-opacity="0.1"/>
    </linearGradient>
    <clipPath id="fc2-{mode}">
      <rect x="1" y="1" width="828" height="224" rx="16"/>
    </clipPath>
    <style>
      .tw {{ animation: twinkle 3.6s ease-in-out infinite; }}
      .aur {{ animation: aurDrift 10s ease-in-out infinite; }}
      .ecg {{ stroke-dasharray: 180 900; stroke-dashoffset: 1080; animation: ecgSweep 5.2s linear infinite; }}
      .fpulse {{ animation: fp 2.1s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
      @keyframes twinkle {{ 0%, 100% {{ opacity: 0.25; }} 50% {{ opacity: 0.95; }} }}
      @keyframes aurDrift {{ 0%, 100% {{ transform: translateX(0px); }} 50% {{ transform: translateX(-26px); }} }}
      @keyframes ecgSweep {{ from {{ stroke-dashoffset: 1080; }} to {{ stroke-dashoffset: 0; }} }}
      @keyframes fp {{ 0%, 100% {{ transform: scale(1); opacity: 0.9; }} 50% {{ transform: scale(2.1); opacity: 0.15; }} }}
    </style>
  </defs>

  <g clip-path="url(#fc2-{mode})">
    <rect x="0" y="0" width="830" height="226" fill="url(#fbg-{mode})"/>
    <rect x="0" y="0" width="830" height="226" fill="url(#fhalo-{mode})"/>

    <!-- Top twinkling stars -->
    {star_svg}

    <!-- Perspective horizon grid floor -->
    <g>{"".join(grid_lines)}</g>

    <!-- Soft drifting aurora wave -->
    <path class="aur" d="M-40 162 C 120 112, 280 184, 450 132 C 620 82, 740 174, 900 128 L900 236 L-40 236 Z" fill="url(#faur1-{mode})"/>

    <!-- Live oscilloscope heartbeat trace across horizon -->
    <path d="M0 128 H270 L286 128 L296 106 L308 148 L320 96 L332 138 L344 128 H486 L496 118 L508 138 L522 92 L536 146 L548 128 H830"
          fill="none" stroke="url(#ftrace-{mode})" stroke-width="1.3" stroke-opacity="0.42"/>
    <path class="ecg"
          d="M0 128 H270 L286 128 L296 106 L308 148 L320 96 L332 138 L344 128 H486 L496 118 L508 138 L522 92 L536 146 L548 128 H830"
          fill="none" stroke="{t["accent"]}" stroke-width="2.4" stroke-linecap="round"/>

    <!-- Top status pill -->
    <g transform="translate(274, 24)">
      <rect width="282" height="24" rx="12" fill="{t["badge_bg"]}" stroke="{t["border_hi"]}" stroke-width="1"/>
      <circle cx="15" cy="12" r="3.4" fill="{t["success"]}"/>
      <circle cx="15" cy="12" r="3.4" fill="{t["success"]}" class="fpulse"/>
      <text x="27" y="15.5" font-family="{FONT_MONO}" font-size="9.4" font-weight="600" letter-spacing="0.8" fill="{t["accent"]}">END OF README · OPEN FOR SIGNAL</text>
    </g>

    <!-- Headline -->
    <text x="415" y="88" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="25" font-weight="800" letter-spacing="-0.4" fill="url(#ftext-{mode})">Let&#39;s build something resilient, intelligent</text>
    <text x="415" y="114" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="20" font-weight="700" fill="{t["text"]}">and hard to break.</text>

    <!-- Console telemetry strip -->
    <g transform="translate(115, 164)">
      <rect width="600" height="30" rx="15" fill="{t["surface"]}" fill-opacity="0.88" stroke="{t["border_hi"]}" stroke-width="1"/>
      <text x="300" y="19" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.8" letter-spacing="0.6" fill="{t["text_sub"]}">CYBERSECURITY  ·  ARTIFICIAL INTELLIGENCE  ·  EMBEDDED SYSTEMS  ·  REPLY &lt; 24H</text>
    </g>

    <text x="415" y="213" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.6" letter-spacing="1.0" fill="{t["text_sub"]}">TRANSMISSION FROM BENGALURU, INDIA  ·  @SUYASHSHUKLA911-OPS</text>
  </g>

  <rect x="1" y="1" width="828" height="224" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1.2"/>
</svg>'''


# ---------------------------------------------------------------------------
# 6. 3-Column Bottom CTA Connect Cards (268 x 68 each)
# ---------------------------------------------------------------------------

def build_cta_card(kind: str, mode: str) -> str:
    t = THEMES[mode]
    meta = {
        "linkedin": ("LINKEDIN", "in/suyash-shukla", "Fastest reply · daily", "accent", "in"),
        "portfolio": ("PORTFOLIO", "Live Showcase", "Demos, resume &amp; labs", "accent_2", "globe"),
        "email": ("DIRECT EMAIL", "suyash.shukla911@", "gmail.com · Open to collab", "success", "mail"),
    }
    eyebrow, title, sub, col_key, icon_kind = meta[kind]
    col = t[col_key]

    if icon_kind == "in":
        icon_svg = f'<text x="12" y="16.5" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="14" font-weight="800" fill="{col}">in</text>'
    elif icon_kind == "globe":
        icon_svg = (
            f'<circle cx="12" cy="12" r="8" fill="none" stroke="{col}" stroke-width="1.6"/>'
            f'<ellipse cx="12" cy="12" rx="3.8" ry="8" fill="none" stroke="{col}" stroke-width="1.2"/>'
            f'<line x1="4" y1="12" x2="20" y2="12" stroke="{col}" stroke-width="1.2"/>'
        )
    else:
        icon_svg = (
            f'<rect x="4" y="6.5" width="16" height="11" rx="2" fill="none" stroke="{col}" stroke-width="1.6"/>'
            f'<path d="M5 7.5L12 12.6L19 7.5" fill="none" stroke="{col}" stroke-width="1.5" stroke-linejoin="round"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 268 68" width="100%" height="100%" role="img" aria-label="{eyebrow}">
  <rect x="1" y="1" width="266" height="66" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2"/>
  <rect x="14" y="1" width="52" height="2.8" rx="1.4" fill="{col}"/>
  <rect x="14" y="16" width="36" height="36" rx="9" fill="{t["badge_bg"]}" stroke="{col}" stroke-opacity="0.48" stroke-width="1"/>
  <g transform="translate(20, 22)">{icon_svg}</g>
  <text x="61" y="27" font-family="{FONT_MONO}" font-size="8.4" font-weight="700" letter-spacing="0.8" fill="{col}">{eyebrow}</text>
  <text x="61" y="42" font-family="{FONT_DISPLAY}" font-size="13.2" font-weight="700" fill="{t["text"]}">{title}</text>
  <text x="61" y="55" font-family="{FONT_MONO}" font-size="8.6" fill="{t["text_muted"]}">{sub}</text>
  <text x="252" y="40" text-anchor="end" font-family="{FONT_MONO}" font-size="14" font-weight="700" fill="{col}">↗</text>
</svg>'''


def main() -> None:
    avatar_uri = b64_jpeg(ASSETS / "avatar-hero.jpg")
    workshop_uri = b64_jpeg(ASSETS / "workshop-embed.jpg")

    for mode in ("dark", "light"):
        write_svg(ASSETS / f"hero-{mode}.svg", build_hero_v2(mode, avatar_uri))
        write_svg(ASSETS / f"workshop-{mode}.svg", build_workshop(mode, workshop_uri))
        write_svg(ASSETS / f"achievements-{mode}.svg", build_achievements(mode))
        write_svg(ASSETS / f"experience-map-{mode}.svg", build_experience_map(mode))
        write_svg(ASSETS / f"footer-{mode}.svg", build_footer_v2(mode))
        for cta in ("linkedin", "portfolio", "email"):
            write_svg(ASSETS / f"cta-{cta}-{mode}.svg", build_cta_card(cta, mode))

    print("Generated all 16 v2 SVG assets successfully.")


if __name__ == "__main__":
    main()
