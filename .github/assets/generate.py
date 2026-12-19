"""Builds the README banner, the page headers and the section icons in this folder.

    python3 .github/assets/generate.py

Every image comes in a dark and a light version; the Markdown picks one with
<picture><source media="(prefers-color-scheme: dark)">. Icons are Lucide (ISC, see LUCIDE-LICENSE):
to use another one, copy the inner SVG elements from https://lucide.dev into lucide-icons.json under its name.
A new page header is one more line in PAGES.
"""
import json, os

OUT = os.path.dirname(os.path.abspath(__file__))
I = json.load(open(f"{OUT}/lucide-icons.json"))
os.makedirs(f"{OUT}/icons", exist_ok=True)
FONT = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
A1, A2 = "#606EF5", "#8A60F0"
T = {
  "dark":  dict(bg="#0b0b12", fg="#f5f5fa", muted="#a3a3b8", dot="#ffffff", dotop=.07, tile="#ffffff", tileop=.05, edge="#ffffff", edgeop=.14, glow=.42, eyebrow="#b8acff"),
  "light": dict(bg="#fbfbfe", fg="#15151b", muted="#5c5c70", dot="#1b1b3a", dotop=.09, tile="#ffffff", tileop=.92, edge="#1b1b3a", edgeop=.10, glow=.20, eyebrow="#5b4fd8"),
}

def icon(name, x, y, size, color, sw=2):
  s = size / 24
  return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{I[name]}</g>'

def defs(t, w, h):
  return f'''<defs>
  <linearGradient id="accent" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{A1}"/><stop offset="1" stop-color="{A2}"/></linearGradient>
  <linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".38"/><stop offset=".55" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <radialGradient id="glow1"><stop offset="0" stop-color="{A2}" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="{A2}" stop-opacity="0"/></radialGradient>
  <radialGradient id="glow2"><stop offset="0" stop-color="{A1}" stop-opacity="{t['glow']*.8}"/><stop offset="1" stop-color="{A1}" stop-opacity="0"/></radialGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{t['dot']}" fill-opacity="{t['dotop']}"/></pattern>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".15"/><stop offset=".55" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
  <mask id="dotmask"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="20"/></clipPath>
  <filter id="lift" x="-80%" y="-80%" width="260%" height="260%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#3a2a9e" flood-opacity=".35"/></filter>
</defs>'''

def backdrop(t, w, h, g1, g2):
  return f'''<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="{t['bg']}"/>
  <ellipse cx="{g1[0]}" cy="{g1[1]}" rx="{g1[2]}" ry="{g1[3]}" fill="url(#glow1)"/>
  <ellipse cx="{g2[0]}" cy="{g2[1]}" rx="{g2[2]}" ry="{g2[3]}" fill="url(#glow2)"/>
  <rect width="{w}" height="{h}" fill="url(#dots)" mask="url(#dotmask)"/>
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="19.5" fill="none" stroke="{t['edge']}" stroke-opacity="{t['edgeop']}"/>'''

def hero_tile(x, y, size, name):
  r = size * .25
  return f'''<g filter="url(#lift)"><rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{r}" fill="url(#accent)"/></g>
<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{r}" fill="url(#sheen)"/>
<rect x="{x+1.5}" y="{y+1.5}" width="{size-3}" height="{size-3}" rx="{r-1.5}" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="1.5"/>
{icon(name, x+size*.25, y+size*.25, size*.5, "#fff", 1.75)}'''

def glass_tile(t, cx, cy, size, name, label):
  x, y, r = cx-size/2, cy-size/2, size*.27
  return f'''<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{r}" fill="{t['bg']}"/>
<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{r}" fill="{t['tile']}" fill-opacity="{t['tileop']}" stroke="{t['edge']}" stroke-opacity="{t['edgeop']+.04}"/>
{icon(name, cx-17, cy-17, 34, "url(#accent)" if False else A2, 1.75)}
<text x="{cx}" y="{cy+size/2+24}" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="600" letter-spacing=".4" fill="{t['muted']}">{label}</text>'''

def banner(mode):
  t, w, h = T[mode], 1280, 400
  cx, cy = 1010, 190
  sats = [(860, 95, "server", "MCP servers"), (1160, 95, "sparkles", "Skills"), (860, 285, "puzzle", "Plugins"), (1160, 285, "bot", "Agents")]
  lines = "".join(f'<path d="M{cx} {cy} C {cx} {sy}, {cx} {sy}, {sx + (38 if sx < cx else -38)} {sy}" fill="none" stroke="url(#accent)" stroke-opacity=".7" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round"/>' for sx, sy, *_ in sats)
  tiles = "".join(glass_tile(t, sx, sy, 76, n, l) for sx, sy, n, l in sats)
  pill_w = 300
  return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="MCP Marketplace by Usama Sarwar">
{defs(t, w, h)}
{backdrop(t, w, h, (1040, 110, 460, 300), (120, 420, 420, 240))}
<rect x="80" y="84" width="{pill_w}" height="32" rx="16" fill="{A2}" fill-opacity=".12" stroke="{A2}" stroke-opacity=".4"/>
<text x="{80+pill_w/2}" y="105" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="700" letter-spacing="1.6" fill="{t['eyebrow']}">MCP SERVERS · PLUGINS · SKILLS</text>
<text x="78" y="198" font-family="{FONT}" font-size="68" font-weight="800" letter-spacing="-2" fill="{t['fg']}">MCP Marketplace</text>
<text x="80" y="244" font-family="{FONT}" font-size="26" font-weight="600" fill="url(#accent)">by Usama Sarwar</text>
<text x="80" y="300" font-family="{FONT}" font-size="19" font-weight="400" fill="{t['muted']}">MCP servers, plugins and agent skills for any AI app.</text>
<text x="80" y="330" font-family="{FONT}" font-size="19" font-weight="400" fill="{t['muted']}">Claude, ChatGPT, Cursor and more. One folder per tool.</text>
{lines}
{tiles}
{hero_tile(cx-56, cy-56, 112, "plug")}
</svg>
'''

def header(mode, name, title, sub):
  t, w, h = T[mode], 1280, 220
  return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
{defs(t, w, h)}
{backdrop(t, w, h, (1120, 40, 420, 220), (60, 260, 300, 160))}
<g opacity=".16">{icon(name, 1030, 30, 160, A2, 1.25)}</g>
{hero_tile(72, 62, 96, name)}
<text x="200" y="112" font-family="{FONT}" font-size="44" font-weight="800" letter-spacing="-1.2" fill="{t['fg']}">{title}</text>
<text x="202" y="150" font-family="{FONT}" font-size="19" fill="{t['muted']}">{sub}</text>
</svg>
'''

PAGES = {
  "contributing": ("git-pull-request", "Contributing", "Report bugs, suggest skills, and add new tools to the marketplace."),
  "code-of-conduct": ("heart-handshake", "Code of conduct", "How we work together in issues, pull requests and discussions."),
  "security": ("shield-check", "Security", "How to report a vulnerability privately, and what's in scope."),
}
def social():
  # GitHub's social preview and the site's og:image (1280 × 640); rendered to social-preview.png by scripts/social-preview.mjs.
  t, w, h = T["dark"], 1280, 640
  cx, cy = 1000, 300
  sats = [(845, 170, "server", "MCP servers"), (1155, 170, "sparkles", "Skills"), (845, 430, "puzzle", "Plugins"), (1155, 430, "bot", "Agents")]
  lines = "".join(f'<path d="M{cx} {cy} C {cx} {sy}, {cx} {sy}, {sx + (44 if sx < cx else -44)} {sy}" fill="none" stroke="url(#accent)" stroke-opacity=".7" stroke-width="2.5" stroke-dasharray="3 8" stroke-linecap="round"/>' for sx, sy, *_ in sats)
  tiles = "".join(glass_tile(t, sx, sy, 88, n, l) for sx, sy, n, l in sats)
  return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="MCP Marketplace by Usama Sarwar">
{defs(t, w, h).replace(f'<rect width="{w}" height="{h}" rx="20"/>', f'<rect width="{w}" height="{h}"/>')}
<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="{t['bg']}"/>
  <ellipse cx="1040" cy="140" rx="560" ry="380" fill="url(#glow1)"/>
  <ellipse cx="80" cy="660" rx="520" ry="300" fill="url(#glow2)"/>
  <rect width="{w}" height="{h}" fill="url(#dots)" mask="url(#dotmask)"/>
</g>
<rect x="80" y="132" width="340" height="38" rx="19" fill="{A2}" fill-opacity=".14" stroke="{A2}" stroke-opacity=".4"/>
<text x="250" y="157" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="700" letter-spacing="1.8" fill="{t['eyebrow']}">MCP SERVERS · PLUGINS · SKILLS</text>
<text x="76" y="268" font-family="{FONT}" font-size="92" font-weight="800" letter-spacing="-3" fill="{t['fg']}">MCP</text>
<text x="76" y="364" font-family="{FONT}" font-size="92" font-weight="800" letter-spacing="-3" fill="{t['fg']}">Marketplace</text>
<text x="80" y="420" font-family="{FONT}" font-size="32" font-weight="600" fill="url(#accent)">by Usama Sarwar</text>
<text x="80" y="478" font-family="{FONT}" font-size="22" fill="{t['muted']}">Plugins and agent skills for any AI app:</text>
<text x="80" y="510" font-family="{FONT}" font-size="22" fill="{t['muted']}">Claude, ChatGPT, Cursor and more.</text>
{icon("globe", 80, 552, 22, A2, 2)}
<text x="112" y="570" font-family="{FONT}" font-size="20" font-weight="600" fill="{t['fg']}">mcp.usama.dev</text>
{lines}
{tiles}
{hero_tile(cx-66, cy-66, 132, "plug")}
</svg>
'''

open(f"{OUT}/social-preview.svg", "w").write(social())
for mode in T:
  open(f"{OUT}/banner-{mode}.svg", "w").write(banner(mode))
  for slug, (n, ti, su) in PAGES.items():
    open(f"{OUT}/header-{slug}-{mode}.svg", "w").write(header(mode, n, ti, su))
# Section icons used in the Markdown, in the accent colour (readable on dark and light).
for n in ["rocket", "blocks", "folder-tree", "git-pull-request", "shield-check", "scale", "heart-handshake", "map", "terminal", "package", "lock", "circle-check", "users", "book-open", "sparkles", "server", "plug"]:
  open(f"{OUT}/icons/{n}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{A2}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>\n')
print(f"Wrote the banner, {len(PAGES)} page headers and the icons to {OUT}")


# Buttons and cards for the Markdown: links drawn as pills, so they line up with their icons and carry no underline.
def text_width(s, size):
  w = 0
  for ch in s:
    if ch in "iljtf'.,:;|! ": w += .32
    elif ch in "mwMW": w += .86
    elif ch.isupper(): w += .68
    else: w += .56
  return w * size

def button(mode, name, label, primary=False):
  t, h, size = T[mode], 40, 15
  w = round(20 + 18 + 8 + text_width(label, size) + 22)
  if primary:
    fill = f'<rect width="{w}" height="{h}" rx="{h/2}" fill="url(#accent)"/><rect width="{w}" height="{h}" rx="{h/2}" fill="url(#sheen)"/><rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="{h/2-.75}" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="1.5"/>'
    ink, glyph = "#fff", "#fff"
  else:
    fill = f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{h/2-.5}" fill="{t["bg"]}" stroke="{t["edge"]}" stroke-opacity="{t["edgeop"]+.08}"/><rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{h/2-.5}" fill="{A2}" fill-opacity=".06"/>'
    ink, glyph = t["fg"], A2
  return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">
<defs><linearGradient id="accent" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{A1}"/><stop offset="1" stop-color="{A2}"/></linearGradient><linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".3"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
{fill}
{icon(name, 20, 11, 18, glyph, 2)}
<text x="46" y="25.5" font-family="{FONT}" font-size="{size}" font-weight="600" fill="{ink}">{label}</text>
</svg>
'''

def card(mode, name, title, lines, link=True, w=400):
  t, h = T[mode], 168 if w >= 400 else 150
  body = "".join(f'<text x="28" y="{(122 if w >= 400 else 108) + i*24}" font-family="{FONT}" font-size="16" fill="{t["muted"]}">{l}</text>' for i, l in enumerate(lines))
  return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
{defs(t, w, h)}
{backdrop(t, w, h, (w - 20, 0, 220, 140), (0, 200, 120, 80))}
{hero_tile(28, 26, 48, name)}
<text x="94" y="58" font-family="{FONT}" font-size="{22 if w >= 400 else 20}" font-weight="700" letter-spacing="-.3" fill="{t['fg']}">{title}</text>
{icon("arrow-up-right", w - 40, 30, 18, t['muted'], 2) if link else ""}
{body}
</svg>
'''

BUTTONS = {
  "website": ("globe", "Website", True),
  "quick-start": ("rocket", "Quick start", False),
  "plugins": ("blocks", "Plugins", False),
  "contributing": ("git-pull-request", "Contributing", False),
  "contact": ("mail", "Contact", False),
  "folder": ("folder-tree", "Folder", False),
  "docs": ("book-open", "Docs", False),
  "report": ("map", "Report or suggest", False),
  "pull-requests": ("git-pull-request", "Pull requests", False),
  "writing-skills": ("sparkles", "Writing skills", False),
  "adding-a-plugin": ("blocks", "Adding a plugin", False),
  "new-issue": ("circle-check", "Open an issue", True),
  "report-vulnerability": ("lock", "Report a vulnerability", True),
  "email": ("mail", "contact@usama.dev", True),
  "whatsapp": ("message-circle", "WhatsApp @UsamaSarwar", False),
  "usama-dev": ("globe", "www.usama.dev", False),
  "github": ("git-branch", "GitHub @UsamaSarwar", False),
}
# Three across: drawn 300 wide so their text stays readable at a third of the page.
CARDS = {
  "contributing": ("git-pull-request", "Contributing", ["Report a bug, suggest a skill", "or add a new plugin."]),
  "security": ("shield-check", "Security", ["Report vulnerabilities", "privately, never in public."]),
  "code-of-conduct": ("heart-handshake", "Code of conduct", ["Be kind, assume good intent,", "keep it about the work."]),
}
FEATURES = {
  "any-client": ("plug", "Any MCP client", ["Claude, ChatGPT, Cursor and", "more: add the server address."], 300),
  "claude-code": ("terminal", "Claude Code", ["Add the marketplace once,", "then /plugin install."], 300),
  "any-agent": ("sparkles", "Any agent", ["Codex, Gemini CLI and more:", "add skills with npx skills."], 300),
  "mcp-server": ("server", "MCP server", ["A remote server any AI app connects", "to, plus a .mcp.json for Claude Code."], 400),
  "agent-skills": ("sparkles", "Agent skills", ["One SKILL.md per area: which tools", "to call, in what order, what to confirm."], 400),
  "one-line-install": ("terminal", "One-line install", ["A server address, a Claude Code", "plugin and a skills folder."], 400),
  "logo-and-docs": ("book-open", "Logo and docs", ["A README with install steps and", "skills, and the logo in assets/."], 400),
}
os.makedirs(f"{OUT}/buttons", exist_ok=True)
os.makedirs(f"{OUT}/cards", exist_ok=True)
for mode in T:
  for slug, (n, label, primary) in BUTTONS.items():
    open(f"{OUT}/buttons/{slug}-{mode}.svg", "w").write(button(mode, n, label, primary))
  for slug, (n, title, lines) in CARDS.items():
    open(f"{OUT}/cards/{slug}-{mode}.svg", "w").write(card(mode, n, title, lines, w=300))
  for slug, (n, title, lines, w) in FEATURES.items():
    open(f"{OUT}/cards/{slug}-{mode}.svg", "w").write(card(mode, n, title, lines, link=False, w=w))
print(f"Wrote {len(BUTTONS)} buttons and {len(CARDS)} cards")


# One card per plugin in the marketplace, drawn from its folder: logo, name, chips, description, server and install.
import base64, re
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
REPO_ROOT = os.path.dirname(os.path.dirname(OUT))

def wrap(text, size, width):
  lines, line = [], ""
  for word in text.split():
    test = f"{line} {word}".strip()
    if text_width(test, size) > width and line:
      lines.append(line); line = word
    else:
      line = test
  return lines + ([line] if line else [])

def esc(s):
  return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def logo_element(path, x, y, size):
  raw = open(path, "rb").read()
  if path.endswith(".svg"):
    svg = raw.decode()
    view = re.search(r'viewBox="([^"]+)"', svg).group(1)
    inner = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", svg.strip())
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{view}">{inner}</svg>'
  return f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="data:image/png;base64,{base64.b64encode(raw).decode()}"/>'

def plugin_card(mode, p):
  t, w = T[mode], 880
  desc = wrap(p["description"], 17, w - 200)
  y_desc = 152
  y_rows = y_desc + len(desc) * 26 + 18
  rows = [("SERVER ADDRESS", p["server"]), ("CLAUDE CODE", f'/plugin install {p["name"]}@{p["market"]}')]
  rows = [r for r in rows if r[1]]
  h = y_rows + len(rows) * 58 + 18
  chips, cx = "", 168
  for label in p["chips"]:
    cw = text_width(label, 13) + 24
    chips += f'<rect x="{cx}" y="84" width="{cw:.0f}" height="26" rx="13" fill="{A2}" fill-opacity=".14" stroke="{A2}" stroke-opacity=".35"/><text x="{cx + cw/2:.0f}" y="101.5" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["eyebrow"]}">{esc(label)}</text>'
    cx += cw + 8
  body = "".join(f'<text x="168" y="{y_desc + i*26}" font-family="{FONT}" font-size="17" fill="{t["muted"]}">{esc(l)}</text>' for i, l in enumerate(desc))
  fields = ""
  for i, (label, value) in enumerate(rows):
    fy = y_rows + i * 58
    fields += f'''<text x="168" y="{fy + 12}" font-family="{FONT}" font-size="11.5" font-weight="700" letter-spacing="1.2" fill="{t["muted"]}">{label}</text>
<rect x="168" y="{fy + 20}" width="{w - 200}" height="32" rx="10" fill="{t["dot"]}" fill-opacity="{.05 if mode == "dark" else .04}" stroke="{t["edge"]}" stroke-opacity="{t["edgeop"]}"/>
<text x="182" y="{fy + 41}" font-family="{MONO}" font-size="14.5" fill="{t["fg"]}">{esc(value)}</text>'''
  return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(p["title"])}">
{defs(t, w, h)}
{backdrop(t, w, h, (w - 60, 0, 360, 220), (0, h, 220, 160))}
<g filter="url(#lift)">{logo_element(p["logo"], 32, 32, 112)}</g>
<text x="168" y="66" font-family="{FONT}" font-size="30" font-weight="800" letter-spacing="-.6" fill="{t["fg"]}">{esc(p["title"])}</text>
{icon("arrow-up-right", w - 52, 32, 20, t["muted"], 2)}
{chips}
{body}
{fields}
</svg>
'''

market = json.load(open(f"{REPO_ROOT}/.claude-plugin/marketplace.json"))
os.makedirs(f"{OUT}/plugins", exist_ok=True)
for entry in market["plugins"]:
  d = os.path.join(REPO_ROOT, entry["source"][2:])
  logo = next((f"{d}/assets/logo.{x}" for x in ("svg", "png") if os.path.exists(f"{d}/assets/logo.{x}")), None)
  if not logo: continue
  mcp = json.load(open(f"{d}/.mcp.json")) if os.path.exists(f"{d}/.mcp.json") else {}
  server = next((s.get("url") for s in mcp.get("mcpServers", {}).values() if s.get("url")), None)
  skills = len(os.listdir(f"{d}/skills")) if os.path.isdir(f"{d}/skills") else 0
  readme = open(f"{d}/README.md").read() if os.path.exists(f"{d}/README.md") else ""
  h1 = re.search(r"<h1[^>]*>([^<]+)</h1>|^# (.+)$", readme, re.M)
  title = re.sub(r"\s+MCP$", "", (h1.group(1) or h1.group(2)).strip()) if h1 else entry["name"]
  chips = [f'v{entry["version"]}'] + (["Remote MCP", "OAuth"] if server else []) + ([f"{skills} skills"] if skills else [])
  p = dict(name=entry["name"], market=market["name"], title=title, description=entry["description"], server=server, logo=logo, chips=chips)
  for mode in T:
    open(f"{OUT}/plugins/{entry['name']}-{mode}.svg", "w").write(plugin_card(mode, p))
print(f"Wrote {len(market['plugins'])} plugin card(s)")
