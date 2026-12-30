"""Generates animated profile SVGs and README.md. Edit, then run: python build.py"""
from pathlib import Path
from urllib.parse import quote

USERNAME = "Ahmed-AbdAlazez"

LANGUAGES = [  # label, GitHub language name, background colour, accent border
    ("JavaScript", "javascript", "#7a6200", "#f7df1e"),
    ("Python", "python", "#306998", "#ffd43b"),
    ("Dart", "dart", "#00695c", "#40c4ff"),
    ("C++", "c++", "#004482", "#659ad2"),
    ("C", "c", "#555555", "#a8b9cc"),
    ("Assembly", "assembly", "#6e4c13", "#d4a359"),
    ("HTML", "html", "#b83b1d", "#ff7043"),
]

TOOLS = [  # label, filename, background colour, accent border, link
    ("Flutter", "flutter", "#02569b", "#54c5f8", f"https://github.com/{USERNAME}?tab=repositories&q=flutter"),
    ("ESP32", "esp32", "#8a1c1c", "#ff6b6b", f"https://github.com/{USERNAME}?tab=repositories&q=esp32"),
    ("Git", "git", "#8a2b13", "#f05032", f"https://github.com/{USERNAME}?tab=repositories"),
    ("GitHub", "github", "#24292f", "#8b949e", f"https://github.com/{USERNAME}"),
]

BANNER_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="840" height="170" viewBox="0 0 840 170" role="img" aria-label="Hi, I'm Ahmed Abd Alazez (Prof)">
<defs>
  <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#0d1117"/>
    <stop offset="50%" stop-color="#161b22"/>
    <stop offset="100%" stop-color="#0f2942"/>
  </linearGradient>
  <linearGradient id="accent" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#58a6ff"/>
    <stop offset="50%" stop-color="#3fb950"/>
    <stop offset="100%" stop-color="#58a6ff"/>
  </linearGradient>
</defs>
<style>
  .title {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; font-size: 32px; font-weight: 800; fill: #f0f6fc; }}
  .sub {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; font-size: 16px; fill: #8b949e; }}
  .tag {{ font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', monospace; font-size: 13px; fill: #58a6ff; }}
  .pulse {{ animation: pulse 2.2s ease-in-out infinite; }}
  .slide {{ animation: floatbar 4s ease-in-out infinite; }}
  .orb {{ animation: drift 6s ease-in-out infinite; }}
  @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
  @keyframes floatbar {{ 0%, 100% {{ transform: translateX(0); }} 50% {{ transform: translateX(18px); }} }}
  @keyframes drift {{ 0%, 100% {{ transform: translateY(0); opacity: 0.16; }} 50% {{ transform: translateY(-10px); opacity: 0.28; }} }}
  @media (prefers-reduced-motion: reduce) {{ .pulse, .slide, .orb {{ animation: none; }} }}
</style>
<rect width="840" height="170" rx="16" fill="url(#bg)" stroke="#30363d" stroke-width="1.5"/>
<circle class="orb" cx="760" cy="40" r="65" fill="#58a6ff" opacity="0.16"/>
<circle class="orb" cx="700" cy="145" r="45" fill="#3fb950" opacity="0.14"/>
<rect class="slide" x="36" y="138" width="120" height="4" rx="2" fill="url(#accent)"/>
<circle class="pulse" cx="44" cy="42" r="5" fill="#3fb950"/>
<text class="tag" x="58" y="46">AVAILABLE TO COLLABORATE &amp; BUILD</text>
<text class="title" x="36" y="88">Hi, I&#39;m Ahmed Abd Alazez (Prof)</text>
<text class="sub" x="36" y="118">Computer Engineering Student @ Cairo University  &#8226;  Building Real-World Systems</text>
</svg>
"""

BADGE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="136" height="58" viewBox="0 0 136 58" role="img" aria-label="{label}">
<style>
.b{{animation:float 2.6s ease-in-out {delay:.1f}s infinite}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-8px)}}}}
@media (prefers-reduced-motion:reduce){{.b{{animation:none}}}}
</style>
<g class="b">
  <rect x="6" y="12" width="124" height="38" rx="10" fill="{color}" stroke="{border}" stroke-width="1.5"/>
  <text x="68" y="36" text-anchor="middle" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="15" font-weight="700" fill="#ffffff">{label}</text>
</g>
</svg>
"""

OUT = Path(__file__).resolve().parent
ICONS = OUT / "icons"
ICONS.mkdir(exist_ok=True)

(ICONS / "banner.svg").write_text(BANNER_SVG, encoding="utf-8")

lang_links = []
for i, (label, lang, color, border) in enumerate(LANGUAGES):
    name = lang.replace("+", "p")
    (ICONS / f"{name}.svg").write_text(
        BADGE_SVG.format(delay=i * 0.2, color=color, border=border, label=label),
        encoding="utf-8",
    )
    url = f"https://github.com/{USERNAME}?tab=repositories&language={quote(lang)}"
    lang_links.append(f'  <a href="{url}"><img src="./icons/{name}.svg" alt="{label}"></a>')

tool_links = []
for i, (label, name, color, border, url) in enumerate(TOOLS):
    (ICONS / f"{name}.svg").write_text(
        BADGE_SVG.format(delay=i * 0.25, color=color, border=border, label=label),
        encoding="utf-8",
    )
    tool_links.append(f'  <a href="{url}"><img src="./icons/{name}.svg" alt="{label}"></a>')

readme = f"""<p align="center">
  <img src="./icons/banner.svg" alt="Hi, I'm Ahmed Abd Alazez (Prof)" width="100%" />
</p>

<p align="center">
  <a href="#-about-me">About Me</a> •
  <a href="#-languages-i-use">Languages</a> •
  <a href="#-frameworks-embedded--tools">Tech Stack</a> •
  <a href="#-connect-with-me">Connect</a>
</p>

---

## 🚀 About Me
- 🎓 Computer Engineering Student @ Cairo University
- 💡 Passionate about building real-world systems
- 🧠 Interested in AI, Systems, and Problem Solving
- ⚙️ Love turning ideas into practical products
- 🎯 Goal: Become a strong software/AI engineer

---

## 💻 Languages I Use
<sub>Click any animated badge to filter my repositories by language.</sub>

<p align="center">
{chr(10).join(lang_links)}
</p>

## 🛠️ Frameworks, Embedded & Tools

<p align="center">
{chr(10).join(tool_links)}
</p>

<details>
<summary><b>📂 Quick Explore (Click to expand)</b></summary>

- **All Repositories:** [github.com/{USERNAME}?tab=repositories](https://github.com/{USERNAME}?tab=repositories)
- **Focus Areas:** AI, Systems Engineering, Embedded Systems (ESP32), Cross-Platform Apps (Flutter)
- **Update This Profile:** Edit `build.py` and run `python build.py` to regenerate the animated SVG badges and this README.

</details>

---

## 📫 Connect with Me

- **LinkedIn:** [linkedin.com/in/ahmed-abd-alazez-730048241](https://www.linkedin.com/in/ahmed-abd-alazez-730048241)
- **Email:** [ahmedabdalazez983@gmail.com](mailto:ahmedabdalazez983@gmail.com)

---

<p align="center">💬 Always learning, always building 🚀</p>
"""

(OUT / "README.md").write_text(readme, encoding="utf-8")
print(f"Generated {len(LANGUAGES)} language badges, {len(TOOLS)} tool badges, banner.svg, and README.md")
