// Builds the static site for GitHub Pages into _site/ from the marketplace and each plugin folder:
//   node scripts/build-site.mjs
// No dependencies. The workflow in .github/workflows/pages.yml deploys it to https://mcp.usama.dev.
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import path from "node:path";

const root = path.resolve(import.meta.dirname, "..");
const out = path.join(root, "_site");
const read = (p) => readFileSync(path.join(root, p), "utf8");
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const REPO = "UsamaSarwar/mcp";
const SITE = "https://mcp.usama.dev";

const market = JSON.parse(read(".claude-plugin/marketplace.json"));
const icons = JSON.parse(read(".github/assets/lucide-icons.json"));
const icon = (n, cls = "icon") => `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${icons[n]}</svg>`;

rmSync(out, { recursive: true, force: true });
mkdirSync(out, { recursive: true });

const plugins = market.plugins.map((entry) => {
  const dir = entry.source.replace(/^\.\//, "");
  const manifest = JSON.parse(read(`${dir}/.claude-plugin/plugin.json`));
  const mcp = existsSync(path.join(root, dir, ".mcp.json")) ? JSON.parse(read(`${dir}/.mcp.json`)) : null;
  const server = mcp ? Object.values(mcp.mcpServers ?? {}).find((s) => s.url)?.url : null;
  const skillsDir = path.join(root, dir, "skills");
  const skills = (existsSync(skillsDir) ? readdirSync(skillsDir) : []).sort().map((name) => {
    const front = read(`${dir}/skills/${name}/SKILL.md`).match(/^---\n([\s\S]*?)\n---/)?.[1] ?? "";
    return { name, description: front.match(/^description:\s*(.+)$/m)?.[1].trim() ?? "" };
  });
  const logo = ["svg", "png"].map((x) => `${dir}/assets/logo.${x}`).find((p) => existsSync(path.join(root, p)));
  if (logo) { mkdirSync(path.join(out, dir), { recursive: true }); cpSync(path.join(root, logo), path.join(out, dir, path.basename(logo))); }
  return { ...entry, dir, title: titleOf(dir, manifest), homepage: manifest.homepage, server, skills, logo: logo && `${dir}/${path.basename(logo)}` };
});

function titleOf(dir, manifest) {
  const h1 = read(`${dir}/README.md`).match(/<h1[^>]*>([^<]+)<\/h1>|^# (.+)$/m);
  return (h1?.[1] ?? h1?.[2] ?? manifest.name).replace(/\s+MCP$/, "").trim();
}

const copy = (text, label) => `<div class="cmd"><code>${esc(text)}</code><button type="button" class="copy" data-copy="${esc(text)}" aria-label="Copy ${esc(label)}">${icon("copy")}</button></div>`;

const cards = plugins.map((p) => `
<article class="plugin" id="${esc(p.name)}">
  <header>
    ${p.logo ? `<img src="${esc(p.logo)}" width="64" height="64" alt="${esc(p.title)} logo">` : ""}
    <div>
      <h3>${esc(p.title)}</h3>
      <p class="meta"><span class="chip">v${esc(p.version)}</span>${p.server ? `<span class="chip">Remote MCP</span>` : ""}<span class="chip">${p.skills.length} skills</span></p>
    </div>
  </header>
  <p>${esc(p.description)}</p>
  ${p.server ? `<p class="label">Server address, for any MCP client</p>${copy(p.server, "server address")}` : ""}
  <p class="label">Claude Code</p>
  ${copy(`/plugin install ${p.name}@${market.name}`, "install command")}
  <p class="label">Skills for any agent</p>
  ${copy(`npx skills add https://github.com/${REPO}/tree/main/${p.dir}`, "skills command")}
  ${p.skills.length ? `<details><summary>${p.skills.length} skills</summary><ul>${p.skills.map((s) => `<li><code>${esc(s.name)}</code><span>${esc(s.description)}</span></li>`).join("")}</ul></details>` : ""}
  <footer>
    <a href="https://github.com/${REPO}/tree/main/${esc(p.dir)}">${icon("folder-tree")}Folder</a>
    ${p.homepage ? `<a href="${esc(p.homepage)}">${icon("book-open")}Docs</a>` : ""}
  </footer>
</article>`).join("");

const description = market.metadata?.description ?? "MCP servers, plugins and agent skills for any AI app.";
const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MCP Marketplace by Usama Sarwar</title>
<meta name="description" content="${esc(description)}">
<link rel="canonical" href="${SITE}/">
<meta property="og:title" content="MCP Marketplace by Usama Sarwar">
<meta property="og:description" content="${esc(description)}">
<meta property="og:url" content="${SITE}/">
<meta property="og:type" content="website">
<meta property="og:image" content="${SITE}/social-preview.png">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta property="og:image:alt" content="MCP Marketplace by Usama Sarwar: plugins and agent skills for any AI app">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="${SITE}/social-preview.png">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<style>
:root{--bg:#fbfbfe;--fg:#15151b;--muted:#5c5c70;--card:#ffffff;--line:#1b1b3a1a;--soft:#8a60f014;--accent:#6b55e6;--a1:#606ef5;--a2:#8a60f0;--code:#f3f2fa}
@media (prefers-color-scheme:dark){:root{--bg:#0b0b12;--fg:#f5f5fa;--muted:#a3a3b8;--card:#ffffff0a;--line:#ffffff1f;--soft:#8a60f01f;--accent:#b8acff;--code:#ffffff0d}}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
body::before{content:"";position:fixed;inset:0;z-index:-1;background:radial-gradient(40rem 26rem at 85% -5%,#8a60f033,transparent 70%),radial-gradient(34rem 22rem at -5% 105%,#606ef526,transparent 70%)}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 24px}
.icon{width:18px;height:18px;flex:none}
nav{display:flex;align-items:center;justify-content:space-between;padding:20px 0}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;text-decoration:none}
.tile{display:grid;place-items:center;width:34px;height:34px;border-radius:10px;color:#fff;background:linear-gradient(135deg,var(--a1),var(--a2));box-shadow:inset 0 0 0 1px #ffffff66,0 6px 16px #3a2a9e40}
.links{display:flex;gap:6px}
.links a,.btn{display:inline-flex;align-items:center;gap:8px;padding:8px 16px;border-radius:999px;text-decoration:none;font-weight:600;font-size:14px;border:1px solid var(--line);background:var(--card)}
.links a:hover,.btn:hover{border-color:var(--accent)}
.btn.primary{color:#fff;border-color:transparent;background:linear-gradient(135deg,var(--a1),var(--a2));box-shadow:inset 0 0 0 1px #ffffff55}
.hero{padding:72px 0 56px}
.eyebrow{display:inline-block;padding:4px 14px;border-radius:999px;font-size:12px;font-weight:700;letter-spacing:.12em;color:var(--accent);background:var(--soft);border:1px solid #8a60f055}
h1{font-size:clamp(44px,7vw,76px);line-height:1.02;letter-spacing:-.035em;margin:20px 0 8px}
.by{font-size:24px;font-weight:600;margin:0 0 20px;background:linear-gradient(90deg,var(--a1),var(--a2));-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{font-size:19px;color:var(--muted);max-width:620px;margin:0 0 28px}
.actions{display:flex;gap:10px;flex-wrap:wrap}
h2{font-size:28px;letter-spacing:-.02em;margin:0 0 8px}
section{padding:40px 0}
.sub{color:var(--muted);margin:0 0 24px}
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.way,.plugin{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px}
.way h3{display:flex;align-items:center;gap:10px;margin:0 0 6px;font-size:17px}
.way h3 .icon{color:var(--accent)}
.way p{margin:0;color:var(--muted);font-size:15px}
.plugin header{display:flex;gap:16px;align-items:center;margin-bottom:12px}
.plugin header img{border-radius:16px}
.plugin h3{margin:0;font-size:22px}
.meta{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0 0}
.chip{font-size:12px;font-weight:600;padding:2px 10px;border-radius:999px;background:var(--soft);color:var(--accent)}
.plugin>p{color:var(--muted);margin:0 0 14px}
.label{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:14px 0 6px}
.cmd{display:flex;align-items:center;gap:8px;background:var(--code);border:1px solid var(--line);border-radius:10px;padding:6px 6px 6px 12px}
.cmd code{flex:1;overflow-x:auto;white-space:nowrap;font:13px/1.6 ui-monospace,SFMono-Regular,Menlo,monospace}
.copy{display:grid;place-items:center;width:32px;height:32px;border-radius:999px;border:0;background:transparent;color:var(--muted);cursor:pointer}
.copy:hover,.copy:focus-visible{color:var(--accent);background:var(--soft)}
.copy .icon{width:16px;height:16px}
details{margin-top:16px;border-top:1px solid var(--line);padding-top:12px}
summary{cursor:pointer;font-weight:600}
details ul{list-style:none;padding:0;margin:10px 0 0;display:grid;gap:10px}
details li{display:grid;gap:2px;font-size:14px}
details li code{font:600 13px ui-monospace,SFMono-Regular,Menlo,monospace}
details li span{color:var(--muted)}
.plugin footer{display:flex;gap:16px;margin-top:16px}
.plugin footer a{display:inline-flex;align-items:center;gap:6px;font-weight:600;font-size:14px;text-decoration:none;color:var(--accent)}
.soon{align-self:start;min-height:220px;border:1px dashed var(--line);border-radius:18px;padding:22px;display:grid;place-items:center;text-align:center;color:var(--muted)}
pre{background:var(--code);border:1px solid var(--line);border-radius:14px;padding:16px 18px;overflow-x:auto;font:14px/1.7 ui-monospace,SFMono-Regular,Menlo,monospace}
.site-footer{margin-top:56px;padding:40px 0 32px;border-top:1px solid var(--line)}
.foot-grid{display:grid;gap:32px;grid-template-columns:1.6fr repeat(3,1fr)}
@media (max-width:820px){.foot-grid{grid-template-columns:1fr 1fr}.foot-brand{grid-column:1/-1}}
@media (max-width:480px){.foot-grid{grid-template-columns:1fr}}
.foot-brand p{color:var(--muted);font-size:14px;margin:12px 0 16px;max-width:320px}
.foot-grid nav{display:flex;flex-direction:column;align-items:flex-start;justify-content:flex-start;gap:10px;padding:0}
.foot-grid h3{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:6px 0 4px}
.foot-grid nav a{display:inline-flex;align-items:center;gap:8px;font-size:14px;text-decoration:none;color:var(--fg)}
.foot-grid nav a:hover{color:var(--accent)}
.foot-grid nav .icon{width:16px;height:16px;color:var(--accent)}
.foot-bar{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:36px;padding-top:20px;border-top:1px solid var(--line);color:var(--muted);font-size:13px}
.foot-bar a{color:var(--muted)}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style>
</head>
<body>
<div class="wrap">
<nav aria-label="Main">
  <a class="brand" href="./"><span class="tile">${icon("plug")}</span>MCP Marketplace</a>
  <div class="links"><a href="#plugins">Plugins</a><a href="https://github.com/${REPO}">${icon("git-branch")}GitHub</a></div>
</nav>

<main>
<section class="hero">
  <span class="eyebrow">MCP SERVERS · PLUGINS · SKILLS</span>
  <h1>MCP Marketplace</h1>
  <p class="by">by Usama Sarwar</p>
  <p class="lead">MCP servers, plugins and agent skills for any AI app: Claude, ChatGPT, Cursor, VS Code and more. One folder per tool, ready to connect.</p>
  <div class="actions">
    <a class="btn primary" href="#plugins">${icon("blocks")}Browse plugins</a>
    <a class="btn" href="https://github.com/${REPO}">${icon("git-branch")}View on GitHub</a>
  </div>
</section>

<section aria-labelledby="connect">
  <h2 id="connect">Connect any AI app</h2>
  <p class="sub">Every plugin speaks the <a href="https://modelcontextprotocol.io">Model Context Protocol</a>. Pick the way that fits yours.</p>
  <div class="grid">
    <div class="way"><h3>${icon("plug")}Any MCP client</h3><p>Claude, ChatGPT, Cursor, VS Code and others: add the plugin's server address as a custom connector, then sign in.</p></div>
    <div class="way"><h3>${icon("terminal")}Claude Code</h3><p>Add this marketplace once, then install a plugin's server and skills together.</p></div>
    <div class="way"><h3>${icon("sparkles")}Any agent</h3><p>Codex, Gemini CLI, Cursor and more can add a plugin's skills with <code>npx skills</code>.</p></div>
  </div>
  <pre># Claude Code: add the marketplace once
/plugin marketplace add ${REPO}</pre>
</section>

<section aria-labelledby="plugins">
  <h2 id="plugins">Plugins</h2>
  <p class="sub">${plugins.length} plugin${plugins.length === 1 ? "" : "s"}, each with its server, skills and docs.</p>
  <div class="grid">${cards}
    <div class="soon"><div>${icon("package")}<p>More plugins are on the way.</p></div></div>
  </div>
</section>
</main>

<footer class="site-footer">
  <div class="foot-grid">
    <div class="foot-brand">
      <a class="brand" href="./"><span class="tile">${icon("plug")}</span>MCP Marketplace</a>
      <p>MCP servers, plugins and agent skills for any AI app. An independent project by Usama Sarwar.</p>
      <a class="btn primary" href="https://github.com/${REPO}">${icon("star")}Star on GitHub</a>
    </div>
    <nav aria-label="Marketplace">
      <h3>Marketplace</h3>
      <a href="#plugins">${icon("blocks")}Plugins</a>
      <a href="#connect">${icon("plug")}Connect an AI app</a>
      <a href="https://github.com/${REPO}/releases">${icon("package")}Releases</a>
      <a href="https://github.com/${REPO}">${icon("git-branch")}Source code</a>
    </nav>
    <nav aria-label="Community">
      <h3>Community</h3>
      <a href="https://github.com/${REPO}/blob/main/CONTRIBUTING.md">${icon("git-pull-request")}Contributing</a>
      <a href="https://github.com/${REPO}/issues/new/choose">${icon("circle-check")}Open an issue</a>
      <a href="https://github.com/${REPO}/blob/main/SECURITY.md">${icon("shield-check")}Security</a>
      <a href="https://github.com/${REPO}/blob/main/CODE_OF_CONDUCT.md">${icon("heart-handshake")}Code of conduct</a>
    </nav>
    <nav aria-label="Contact">
      <h3>Contact</h3>
      <a href="mailto:contact@usama.dev">${icon("mail")}contact@usama.dev</a>
      <a href="https://wa.me/923100007773">${icon("message-circle")}WhatsApp @UsamaSarwar</a>
      <a href="https://www.usama.dev">${icon("globe")}www.usama.dev</a>
      <a href="https://github.com/UsamaSarwar">${icon("git-branch")}@UsamaSarwar</a>
    </nav>
  </div>
  <div class="foot-bar">
    <span>© ${new Date().getFullYear()} Usama Sarwar · <a href="https://github.com/${REPO}/blob/main/LICENSE">MIT license</a></span>
    <span>Each tool's name and logo belong to its owner. Icons by <a href="https://lucide.dev">Lucide</a>.</span>
  </div>
</footer>
</div>
<script>
document.addEventListener("click", async (e) => {
  const b = e.target.closest(".copy"); if (!b) return;
  await navigator.clipboard.writeText(b.dataset.copy);
  const was = b.getAttribute("aria-label"); b.setAttribute("aria-label", "Copied"); b.style.color = "var(--accent)";
  setTimeout(() => { b.setAttribute("aria-label", was); b.style.color = ""; }, 1500);
});
</script>
</body>
</html>
`;

writeFileSync(path.join(out, "index.html"), html);
writeFileSync(path.join(out, "favicon.svg"), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#606EF5"/><stop offset="1" stop-color="#8A60F0"/></linearGradient></defs><rect width="32" height="32" rx="8" fill="url(#a)"/><g transform="translate(6 6) scale(.8333)" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">${icons.plug}</g></svg>\n`);
cpSync(path.join(root, ".claude-plugin"), path.join(out, ".claude-plugin"), { recursive: true });
writeFileSync(path.join(out, ".nojekyll"), "");
cpSync(path.join(root, ".github/assets/social-preview.png"), path.join(out, "social-preview.png"));
console.log(`Built _site/ with ${plugins.length} plugin(s).`);
