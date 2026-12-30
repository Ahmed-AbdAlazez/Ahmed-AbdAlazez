"""Generates an interactive, animated GitHub profile README and self-contained SVGs.

Edit the data below, then run: python build.py
"""
from html import escape
from pathlib import Path
from urllib.parse import quote

USERNAME = "Ahmed-AbdAlazez"

# Derived directly from Ahmed's GitHub repositories
LANGUAGES = [
    # (label, github_lang_query, icon_text, c1, c2, glow)
    ("JavaScript", "javascript", "JS", "#2c2400", "#594800", "#f7df1e"),
    ("Python", "python", "Py", "#10283d", "#1e4b73", "#ffd43b"),
    ("Dart", "dart", "D", "#012b36", "#025d73", "#40c4ff"),
    ("C++", "c++", "C+", "#0d2440", "#194a82", "#659ad2"),
    ("C", "c", "C", "#1f242d", "#3b4352", "#a8b9cc"),
    ("ARM Assembly", "assembly", "ASM", "#2b1d08", "#573b10", "#f0a500"),
    ("HTML", "html", "HT", "#36140c", "#6e2918", "#ff7043"),
    ("CSS", "css", "CS", "#0c223b", "#18467a", "#38bdf8"),
    ("SQL", "tsql", "DB", "#1e1633", "#3d2c66", "#a78bfa"),
]

TOOLS = [
    # (label, filename, icon_text, c1, c2, glow, url)
    ("Flutter", "flutter", "Fl", "#062742", "#0c528c", "#54c5f8",
     f"https://github.com/{USERNAME}/SoundSight"),
    ("Node.js", "nodejs", "N", "#0e2914", "#1c5428", "#68d391",
     f"https://github.com/{USERNAME}/MSAsmaa"),
    ("Express", "express", "Ex", "#1c2026", "#373f4a", "#cbd5e1",
     f"https://github.com/{USERNAME}/MSAsmaa"),
    ("React", "react", "Re", "#082936", "#10556e", "#61dafb",
     f"https://github.com/{USERNAME}/MSAsmaa"),
    ("Prisma", "prisma", "Pr", "#0f172a", "#1e2f4f", "#818cf8",
     f"https://github.com/{USERNAME}/MSAsmaa"),
    ("PostgreSQL", "postgresql", "PG", "#10233d", "#20477a", "#60a5fa",
     f"https://github.com/{USERNAME}/MSAsmaa"),
    ("Vite", "vite", "Vi", "#24133d", "#4c2680", "#c084fc",
     f"https://github.com/{USERNAME}/MSAsmaa"),
    ("Socket.IO", "socketio", "IO", "#181d24", "#323c4a", "#38bdf8",
     f"https://github.com/{USERNAME}/tabibak"),
    ("Docker", "docker", "Dk", "#07263d", "#0e4d7a", "#2496ed",
     f"https://github.com/{USERNAME}/ClubHub"),
    ("RAG / AI", "rag", "AI", "#291036", "#54206e", "#e879f9",
     f"https://github.com/{USERNAME}/Medical-RAG"),
    ("ESP32", "esp32", "IoT", "#360e12", "#6e1c24", "#fb7185",
     f"https://github.com/{USERNAME}/SoundSight"),
    ("STM32", "stm32", "MCU", "#092638", "#124e73", "#2dd4bf",
     f"https://github.com/{USERNAME}/Robotic-Nurse-Ziko-"),
]

PROJECTS = [
    # (title, tag, desc_line1, desc_line2, accent, url)
    ("SoundSight", "Dart • Flutter • ESP32  ★ 4",
     "Real-time voice transcription app with",
     "Bluetooth relay to an ESP32 OLED display.",
     "#40c4ff", f"https://github.com/{USERNAME}/SoundSight"),
    ("Medical-RAG", "Python • RAG • Groq LLM  ★ 1",
     "ADHD clinical guidance assistant grounded",
     "in PDFs with hybrid retrieval & citations.",
     "#e879f9", f"https://github.com/{USERNAME}/Medical-RAG"),
    ("MSAsmaa", "React • Node • Prisma • PostgreSQL",
     "Full-stack educational platform with exams,",
     "live sessions, whiteboard & Supabase.",
     "#68d391", f"https://github.com/{USERNAME}/MSAsmaa"),
    ("Robotic-Nurse-Ziko-", "ARM Assembly • STM32F401",
     "Robotic nurse assistant with GSM alerts,",
     "temp sensing, LCD, audio & robotic arm.",
     "#f0a500", f"https://github.com/{USERNAME}/Robotic-Nurse-Ziko-"),
    ("kashkoul", "HTML • CSS • JS • Node.js  ★ 1",
     "Showcase website and resource hub for",
     "Kashkoul Notebook Box.",
     "#ff7043", f"https://github.com/{USERNAME}/kashkoul"),
    ("ClubHub", "JavaScript • T-SQL • Docker",
     "Full-stack club management platform with",
     "containerized backend and SQL database.",
     "#38bdf8", f"https://github.com/{USERNAME}/ClubHub"),
]

BANNER_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="880" height="240" viewBox="0 0 880 240" role="img" aria-label="Ahmed Abd Alazez — Computer Engineering Student">
<defs>
  <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#06090f"/>
    <stop offset="55%" stop-color="#0d1522"/>
    <stop offset="100%" stop-color="#0a1f2e"/>
  </linearGradient>
  <radialGradient id="glowA" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.32"/>
    <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowB" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#34d399" stop-opacity="0.28"/>
    <stop offset="100%" stop-color="#34d399" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowC" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#a78bfa" stop-opacity="0.24"/>
    <stop offset="100%" stop-color="#a78bfa" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="nameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#ffffff"/>
    <stop offset="55%" stop-color="#7dd3fc"/>
    <stop offset="100%" stop-color="#6ee7b7"/>
  </linearGradient>
  <linearGradient id="scan" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
    <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.95"/>
    <stop offset="100%" stop-color="#34d399" stop-opacity="0"/>
  </linearGradient>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#1e293b" stroke-width="0.7" opacity="0.55"/>
  </pattern>
  <clipPath id="cardClip">
    <rect width="880" height="240" rx="18"/>
  </clipPath>
</defs>

<style>
  .chrome { font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', monospace; font-size: 12px; fill: #64748b; }
  .prompt { font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', monospace; font-size: 13px; fill: #34d399; font-weight: 600; }
  .name { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; font-size: 38px; font-weight: 800; fill: url(#nameGrad); letter-spacing: -0.5px; }
  .role { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; font-size: 17px; fill: #cbd5e1; font-weight: 500; opacity: 0; }
  .pill { font-family: 'SFMono-Regular', Consolas, monospace; font-size: 11px; fill: #94a3b8; font-weight: 600; }
  .cursor { animation: blink 1s steps(1) infinite; }
  .scanline { animation: sweep 5.5s ease-in-out infinite; }
  .blobA { animation: driftA 9s ease-in-out infinite; }
  .blobB { animation: driftB 11s ease-in-out infinite; }
  .blobC { animation: driftC 13s ease-in-out infinite; }
  .dotPulse { animation: pulse 2s ease-in-out infinite; }

  .r1 { animation: cycle 9s ease-in-out 0s infinite; }
  .r2 { animation: cycle 9s ease-in-out 3s infinite; }
  .r3 { animation: cycle 9s ease-in-out 6s infinite; }

  .bar { transform-box: fill-box; transform-origin: center bottom; animation: eq 1.4s ease-in-out infinite; }
  .b1 { animation-delay: 0.0s; }
  .b2 { animation-delay: 0.18s; }
  .b3 { animation-delay: 0.36s; }
  .b4 { animation-delay: 0.12s; }
  .b5 { animation-delay: 0.44s; }
  .b6 { animation-delay: 0.28s; }
  .b7 { animation-delay: 0.08s; }

  .node { animation: nodeGlow 3.2s ease-in-out infinite; }
  .n2 { animation-delay: 1.0s; }
  .n3 { animation-delay: 2.0s; }

  @keyframes blink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
  @keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.3; } }
  @keyframes sweep { 0% { transform: translateX(-280px); opacity: 0; } 20% { opacity: 1; } 80% { opacity: 1; } 100% { transform: translateX(880px); opacity: 0; } }
  @keyframes driftA { 0%, 100% { transform: translate(0, 0); } 50% { transform: translate(-28px, 18px); } }
  @keyframes driftB { 0%, 100% { transform: translate(0, 0); } 50% { transform: translate(24px, -22px); } }
  @keyframes driftC { 0%, 100% { transform: translate(0, 0); } 50% { transform: translate(-18px, -16px); } }
  @keyframes cycle {
    0% { opacity: 0; transform: translateY(10px); }
    6%, 28% { opacity: 1; transform: translateY(0); }
    34%, 100% { opacity: 0; transform: translateY(-10px); }
  }
  @keyframes eq {
    0%, 100% { transform: scaleY(0.28); opacity: 0.55; }
    50% { transform: scaleY(1); opacity: 1; }
  }
  @keyframes nodeGlow {
    0%, 100% { opacity: 0.35; }
    50% { opacity: 1; }
  }
  @media (prefers-reduced-motion: reduce) {
    .cursor, .scanline, .blobA, .blobB, .blobC, .dotPulse, .r2, .r3, .bar, .node { animation: none; }
    .r1 { animation: none; opacity: 1; }
  }
</style>

<g clip-path="url(#cardClip)">
  <!-- Background & animated grid -->
  <rect width="880" height="240" fill="url(#bg)"/>
  <rect width="880" height="240" fill="url(#grid)"/>

  <!-- Ambient drifting glows -->
  <circle class="blobA" cx="760" cy="40" r="190" fill="url(#glowA)"/>
  <circle class="blobB" cx="140" cy="215" r="170" fill="url(#glowB)"/>
  <circle class="blobC" cx="560" cy="200" r="150" fill="url(#glowC)"/>

  <!-- Top window bar -->
  <rect width="880" height="36" fill="#0b1220" opacity="0.72"/>
  <line x1="0" y1="36" x2="880" y2="36" stroke="#1e293b" stroke-width="1"/>
  <circle cx="24" cy="18" r="5" fill="#f87171"/>
  <circle cx="42" cy="18" r="5" fill="#fbbf24"/>
  <circle cx="60" cy="18" r="5" fill="#34d399"/>
  <text class="chrome" x="82" y="22">~/ahmed-abdalazez/profile.sh</text>

  <!-- Live status badge -->
  <rect x="706" y="8" width="154" height="20" rx="10" fill="#064e3b" fill-opacity="0.55" stroke="#10b981" stroke-opacity="0.6" stroke-width="1"/>
  <circle class="dotPulse" cx="720" cy="18" r="3.5" fill="#34d399"/>
  <text class="pill" x="731" y="22" fill="#a7f3d0">OPEN TO BUILD</text>

  <!-- Scanning beam on top edge -->
  <rect class="scanline" x="0" y="0" width="260" height="2.5" fill="url(#scan)"/>

  <!-- Main text block -->
  <text class="prompt" x="42" y="76">&gt; whoami</text>
  <rect class="cursor" x="112" y="64" width="7" height="14" rx="1" fill="#34d399"/>
  <text class="name" x="42" y="122">Ahmed Abd Alazez</text>

  <!-- Cycling role lines -->
  <text class="role r1" x="42" y="158">Computer Engineering Student @ Cairo University</text>
  <text class="role r2" x="42" y="158">Full-Stack • AI (RAG) • Embedded Systems Builder</text>
  <text class="role r3" x="42" y="158">Flutter • Node.js • Python • C/C++ • ARM Assembly</text>

  <!-- Quick focus pills -->
  <g transform="translate(42, 182)">
    <rect x="0" y="0" width="96" height="26" rx="13" fill="#0f172a" stroke="#38bdf8" stroke-opacity="0.55"/>
    <text class="pill" x="48" y="17" text-anchor="middle" fill="#bae6fd">AI &amp; RAG</text>

    <rect x="108" y="0" width="114" height="26" rx="13" fill="#0f172a" stroke="#34d399" stroke-opacity="0.55"/>
    <text class="pill" x="165" y="17" text-anchor="middle" fill="#a7f3d0">Full-Stack</text>

    <rect x="234" y="0" width="116" height="26" rx="13" fill="#0f172a" stroke="#f0a500" stroke-opacity="0.55"/>
    <text class="pill" x="292" y="17" text-anchor="middle" fill="#fde68a">Embedded</text>

    <rect x="362" y="0" width="96" height="26" rx="13" fill="#0f172a" stroke="#a78bfa" stroke-opacity="0.55"/>
    <text class="pill" x="410" y="17" text-anchor="middle" fill="#ddd6fe">Flutter</text>
  </g>

  <!-- Right-side circuit graphic + animated equalizer (nod to SoundSight & STM32) -->
  <g transform="translate(650, 56)" opacity="0.9">
    <!-- Subtle circuit traces -->
    <path d="M 10 130 L 58 130 L 78 110 L 185 110" fill="none" stroke="#1e3a5f" stroke-width="1.5"/>
    <path d="M 35 150 L 90 150 L 112 128 L 190 128" fill="none" stroke="#134e4a" stroke-width="1.5"/>
    <circle class="node n1" cx="58" cy="130" r="3.5" fill="#38bdf8"/>
    <circle class="node n2" cx="112" cy="128" r="3.5" fill="#34d399"/>
    <circle class="node n3" cx="185" cy="110" r="3.5" fill="#a78bfa"/>

    <!-- Glass card behind waveform -->
    <rect x="26" y="12" width="154" height="84" rx="14" fill="#0f172a" fill-opacity="0.72" stroke="#334155" stroke-width="1.2"/>
    <text class="chrome" x="103" y="32" text-anchor="middle" fill="#7dd3fc" font-size="10">LIVE SIGNAL</text>
    <!-- Animated bars -->
    <rect class="bar b1" x="50" y="42" width="9" height="40" rx="4.5" fill="#38bdf8"/>
    <rect class="bar b2" x="66" y="42" width="9" height="40" rx="4.5" fill="#34d399"/>
    <rect class="bar b3" x="82" y="42" width="9" height="40" rx="4.5" fill="#7dd3fc"/>
    <rect class="bar b4" x="98" y="42" width="9" height="40" rx="4.5" fill="#a78bfa"/>
    <rect class="bar b5" x="114" y="42" width="9" height="40" rx="4.5" fill="#34d399"/>
    <rect class="bar b6" x="130" y="42" width="9" height="40" rx="4.5" fill="#38bdf8"/>
    <rect class="bar b7" x="146" y="42" width="9" height="40" rx="4.5" fill="#6ee7b7"/>
  </g>
</g>
<rect width="880" height="240" rx="18" fill="none" stroke="#1e293b" stroke-width="1.5"/>
</svg>
"""

DIVIDER_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="880" height="16" viewBox="0 0 880 16" role="presentation">
<defs>
  <linearGradient id="divGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
    <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.95"/>
    <stop offset="100%" stop-color="#34d399" stop-opacity="0"/>
  </linearGradient>
</defs>
<style>
  .beam { animation: slide 4.5s ease-in-out infinite; }
  @keyframes slide { 0% { transform: translateX(-220px); } 100% { transform: translateX(880px); } }
  @media (prefers-reduced-motion: reduce) { .beam { animation: none; } }
</style>
<rect x="0" y="7" width="880" height="2" rx="1" fill="#1e293b" opacity="0.6"/>
<rect class="beam" x="0" y="6" width="220" height="4" rx="2" fill="url(#divGrad)"/>
</svg>
"""

BADGE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="56" viewBox="0 0 {w} 56" role="img" aria-label="{label_esc}">
<defs>
  <linearGradient id="bg_{uid}" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="{c1}"/>
    <stop offset="100%" stop-color="{c2}"/>
  </linearGradient>
  <linearGradient id="sh_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
    <stop offset="50%" stop-color="#ffffff" stop-opacity="0.24"/>
    <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="cp_{uid}">
    <rect x="4" y="9" width="{rw}" height="38" rx="11"/>
  </clipPath>
</defs>
<style>
  .card {{ transform-box: fill-box; transform-origin: center; animation: wave 3.2s ease-in-out {delay:.2f}s infinite; }}
  .shimmer {{ animation: shimmer 4.2s ease-in-out {shimmer_delay:.2f}s infinite; }}
  .glowline {{ animation: breathe 3.2s ease-in-out {delay:.2f}s infinite; }}
  @keyframes wave {{
    0%, 100% {{ transform: translateY(0px) rotate(0deg); }}
    50% {{ transform: translateY(-6px) rotate(-0.6deg); }}
  }}
  @keyframes shimmer {{
    0%, 35% {{ transform: translateX(-80px) skewX(-22deg); opacity: 0; }}
    55% {{ opacity: 1; }}
    85%, 100% {{ transform: translateX({sweep_end}px) skewX(-22deg); opacity: 0; }}
  }}
  @keyframes breathe {{
    0%, 100% {{ opacity: 0.45; }}
    50% {{ opacity: 1; }}
  }}
  @media (prefers-reduced-motion: reduce) {{
    .card, .shimmer, .glowline {{ animation: none; }}
  }}
</style>
<g class="card">
  <rect x="4" y="9" width="{rw}" height="38" rx="11" fill="url(#bg_{uid})" stroke="{glow}" stroke-opacity="0.65" stroke-width="1.3"/>
  <g clip-path="url(#cp_{uid})">
    <rect class="shimmer" x="0" y="9" width="44" height="38" fill="url(#sh_{uid})"/>
    <rect class="glowline" x="18" y="45" width="{line_w}" height="2.2" rx="1.1" fill="{glow}"/>
  </g>
  <circle cx="24" cy="28" r="12" fill="#000000" fill-opacity="0.32" stroke="{glow}" stroke-opacity="0.55" stroke-width="1"/>
  <text x="24" y="32" text-anchor="middle" font-family="'SFMono-Regular',Consolas,monospace" font-size="{icon_size}" font-weight="800" fill="{glow}">{icon_esc}</text>
  <text x="{text_x}" y="33" text-anchor="middle" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="13.5" font-weight="700" fill="#f8fafc">{label_esc}</text>
</g>
</svg>
"""

PROJECT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="420" height="118" viewBox="0 0 420 118" role="img" aria-label="{title_esc}">
<defs>
  <linearGradient id="pbg_{uid}" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#0b1120"/>
    <stop offset="100%" stop-color="#111a2e"/>
  </linearGradient>
  <linearGradient id="psh_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{accent}" stop-opacity="0"/>
    <stop offset="50%" stop-color="{accent}" stop-opacity="0.22"/>
    <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="pcp_{uid}">
    <rect x="2" y="2" width="416" height="114" rx="14"/>
  </clipPath>
</defs>
<style>
  .pbar {{ animation: pbreath 3.6s ease-in-out {delay:.2f}s infinite; }}
  .psweep {{ animation: psweep 6.5s ease-in-out {delay:.2f}s infinite; }}
  @keyframes pbreath {{ 0%, 100% {{ opacity: 0.55; }} 50% {{ opacity: 1; }} }}
  @keyframes psweep {{
    0%, 50% {{ transform: translateX(-160px) skewX(-20deg); opacity: 0; }}
    70% {{ opacity: 1; }}
    100% {{ transform: translateX(460px) skewX(-20deg); opacity: 0; }}
  }}
  @media (prefers-reduced-motion: reduce) {{ .pbar, .psweep {{ animation: none; }} }}
</style>
<rect x="2" y="2" width="416" height="114" rx="14" fill="url(#pbg_{uid})" stroke="#1e293b" stroke-width="1.5"/>
<g clip-path="url(#pcp_{uid})">
  <rect class="pbar" x="2" y="2" width="5" height="114" fill="{accent}"/>
  <rect class="psweep" x="0" y="2" width="120" height="114" fill="url(#psh_{uid})"/>
</g>
<text x="22" y="34" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="18" font-weight="800" fill="#f8fafc">{title_esc}</text>
<text x="22" y="54" font-family="'SFMono-Regular',Consolas,monospace" font-size="11.5" font-weight="600" fill="{accent}">{tag_esc}</text>
<text x="22" y="79" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="13" fill="#94a3b8">{d1_esc}</text>
<text x="22" y="98" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="13" fill="#94a3b8">{d2_esc}</text>
</svg>
"""


def make_badge(uid, label, icon_text, c1, c2, glow, delay, shimmer_delay):
    rw = max(124, 52 + len(label) * 9)
    w = rw + 8
    icon_size = 9 if len(icon_text) >= 3 else 11
    text_x = 40 + (rw - 36) / 2
    line_w = max(40, rw - 28)
    return BADGE_SVG.format(
        uid=uid,
        w=w,
        rw=rw,
        sweep_end=w + 50,
        line_w=line_w,
        text_x=f"{text_x:.1f}",
        icon_size=icon_size,
        icon_esc=escape(icon_text),
        label_esc=escape(label),
        c1=c1,
        c2=c2,
        glow=glow,
        delay=delay,
        shimmer_delay=shimmer_delay,
    )


OUT = Path(__file__).resolve().parent
ICONS = OUT / "icons"
ICONS.mkdir(exist_ok=True)

# Clean old SVGs so no stale files remain
for old in ICONS.glob("*.svg"):
    old.unlink()

(ICONS / "banner.svg").write_text(BANNER_SVG, encoding="utf-8")
(ICONS / "divider.svg").write_text(DIVIDER_SVG, encoding="utf-8")

lang_links = []
for i, (label, lang, icon_text, c1, c2, glow) in enumerate(LANGUAGES):
    name = lang.replace("+", "p")
    svg = make_badge(f"l_{name}", label, icon_text, c1, c2, glow, i * 0.22, i * 0.45)
    (ICONS / f"{name}.svg").write_text(svg, encoding="utf-8")
    url = f"https://github.com/{USERNAME}?tab=repositories&language={quote(lang)}"
    lang_links.append(f'  <a href="{url}"><img src="./icons/{name}.svg" alt="{escape(label)}"></a>')

tool_links = []
for i, (label, name, icon_text, c1, c2, glow, url) in enumerate(TOOLS):
    svg = make_badge(f"t_{name}", label, icon_text, c1, c2, glow, i * 0.18, i * 0.38)
    (ICONS / f"{name}.svg").write_text(svg, encoding="utf-8")
    tool_links.append(f'  <a href="{url}"><img src="./icons/{name}.svg" alt="{escape(label)}"></a>')

proj_cards = []
for i, (title, tag, d1, d2, accent, url) in enumerate(PROJECTS):
    fname = f"proj_{title.lower().replace('-', '_').strip('_')}.svg"
    svg = PROJECT_SVG.format(
        uid=f"p_{i}",
        title_esc=escape(title),
        tag_esc=escape(tag),
        d1_esc=escape(d1),
        d2_esc=escape(d2),
        accent=accent,
        delay=i * 0.5,
    )
    (ICONS / fname).write_text(svg, encoding="utf-8")
    proj_cards.append(f'<a href="{url}"><img src="./icons/{fname}" alt="{escape(title)}" width="49%"></a>')

# Pair project cards 2 per row
proj_rows = []
for i in range(0, len(proj_cards), 2):
    proj_rows.append("  " + " ".join(proj_cards[i:i + 2]))

readme = f"""<p align="center">
  <img src="./icons/banner.svg" alt="Ahmed Abd Alazez — Computer Engineering Student" width="100%" />
</p>

<p align="center">
  <a href="#-about-me">About Me</a> •
  <a href="#-featured-projects">Projects</a> •
  <a href="#-languages">Languages</a> •
  <a href="#-frameworks-databases--embedded">Tech Stack</a> •
  <a href="#-connect-with-me">Connect</a>
</p>

<p align="center"><img src="./icons/divider.svg" width="100%" alt="" /></p>

## 🚀 About Me
- 🎓 Computer Engineering Student @ Cairo University
- 💡 Passionate about building real-world systems
- 🧠 Interested in AI, Full-Stack Systems, and Embedded Engineering
- ⚙️ Love turning ideas into practical products
- 🎯 Goal: Become a strong software/AI engineer

<p align="center"><img src="./icons/divider.svg" width="100%" alt="" /></p>

## ✨ Featured Projects
<sub>Built across AI, mobile, full-stack web, and low-level embedded systems — click any card to view the repo.</sub>

<p align="center">
{chr(10).join(proj_rows)}
</p>

<p align="center"><img src="./icons/divider.svg" width="100%" alt="" /></p>

## 💻 Languages
<sub>Picked from my repositories — click any badge to filter my repos by language.</sub>

<p align="center">
{chr(10).join(lang_links)}
</p>

## 🛠️ Frameworks, Databases & Embedded
<sub>Click any badge to jump to a project where I used it.</sub>

<p align="center">
{chr(10).join(tool_links)}
</p>

<details>
<summary><b>📂 More Projects & Quick Links (Click to expand)</b></summary>

- **Flowchart Simulator (C / C++):** [github.com/{USERNAME}/Flowchart](https://github.com/{USERNAME}/Flowchart) — Draw and simulate flowcharts
- **Tabibak (Node.js, Express, Socket.IO):** [github.com/{USERNAME}/tabibak](https://github.com/{USERNAME}/tabibak) — Real-time web platform
- **jobFair30 (HTML):** [github.com/{USERNAME}/jobFair30](https://github.com/{USERNAME}/jobFair30) — Job fair Cairo University page
- **All Repositories:** [github.com/{USERNAME}?tab=repositories](https://github.com/{USERNAME}?tab=repositories)

</details>

<p align="center"><img src="./icons/divider.svg" width="100%" alt="" /></p>

## 📫 Connect with Me

- **LinkedIn:** [linkedin.com/in/ahmed-abd-alazez-730048241](https://www.linkedin.com/in/ahmed-abd-alazez-730048241)
- **Email:** [ahmedabdalazez983@gmail.com](mailto:ahmedabdalazez983@gmail.com)

---

<p align="center">💬 Always learning, always building 🚀</p>
"""

(OUT / "README.md").write_text(readme, encoding="utf-8")
print(f"Generated banner, divider, {len(LANGUAGES)} languages, {len(TOOLS)} tools, {len(PROJECTS)} projects, and README.md")
