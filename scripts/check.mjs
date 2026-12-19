// Checks the marketplace and every plugin folder, with no dependencies: node scripts/check.mjs
import { existsSync, readdirSync, readFileSync } from "node:fs";
import path from "node:path";

const root = path.resolve(import.meta.dirname, "..");
const errors = [];
const fail = (where, why) => errors.push(`${where}: ${why}`);
const read = (p) => readFileSync(path.join(root, p), "utf8");
const json = (p) => {
  try { return JSON.parse(read(p)); } catch (e) { fail(p, `not valid JSON (${e.message})`); return null; }
};
const kebab = /^[a-z0-9]+(-[a-z0-9]+)*$/;

const market = json(".claude-plugin/marketplace.json");
const readme = read("README.md");
const forms = [".github/ISSUE_TEMPLATE/bug_report.yml", ".github/ISSUE_TEMPLATE/feature_request.yml"].map((p) => [p, read(p)]);

if (market) {
  if (!kebab.test(market.name ?? "")) fail("marketplace.json", "name must be kebab-case");
  if (!market.owner?.name) fail("marketplace.json", "owner.name is missing");
  const names = new Set();
  for (const entry of market.plugins ?? []) {
    const where = `plugin ${entry.name}`;
    if (!kebab.test(entry.name ?? "")) fail(where, "name must be kebab-case");
    if (names.has(entry.name)) fail(where, "listed twice");
    names.add(entry.name);
    if (!entry.description) fail(where, "description is missing");
    if (typeof entry.source !== "string" || !entry.source.startsWith("./")) { fail(where, 'source must be a "./<folder>" path'); continue; }
    const dir = entry.source.slice(2);
    if (!existsSync(path.join(root, dir))) { fail(where, `folder ${dir}/ doesn't exist`); continue; }

    const manifest = json(`${dir}/.claude-plugin/plugin.json`);
    if (manifest && manifest.name !== entry.name) fail(`${dir}/.claude-plugin/plugin.json`, `name "${manifest.name}" doesn't match the marketplace entry "${entry.name}"`);
    if (manifest && entry.version && manifest.version !== entry.version) fail(`${dir}/.claude-plugin/plugin.json`, `version ${manifest.version} doesn't match the marketplace entry ${entry.version}`);
    if (existsSync(path.join(root, dir, ".mcp.json"))) json(`${dir}/.mcp.json`);
    if (existsSync(path.join(root, dir, "package.json"))) {
      const pkg = json(`${dir}/package.json`);
      if (pkg && pkg.version !== entry.version) fail(`${dir}/package.json`, `version ${pkg.version} doesn't match the marketplace entry ${entry.version}`);
      if (pkg?.private) fail(`${dir}/package.json`, "is private, so it can't be published to npm");
    }
    if (!existsSync(path.join(root, dir, "README.md"))) fail(dir, "README.md is missing");
    const logo = ["svg", "png"].map((x) => `${dir}/assets/logo.${x}`).find((p) => existsSync(path.join(root, p)));
    if (!logo) fail(dir, "assets/logo.svg (or .png) is missing");
    else if (!readme.includes(`.github/assets/plugins/${entry.name}-light.svg`)) fail("README.md", `no card for ${entry.name} (run python3 .github/assets/generate.py and add it to the Plugins section)`);
    for (const [p, text] of forms) if (!text.includes(`- ${entry.name}\n`)) fail(p, `${entry.name} isn't in the plugin dropdown`);

    const skillsDir = path.join(root, dir, "skills");
    for (const skill of existsSync(skillsDir) ? readdirSync(skillsDir) : []) {
      const p = `${dir}/skills/${skill}/SKILL.md`;
      if (!existsSync(path.join(root, p))) { fail(p, "missing"); continue; }
      const front = read(p).match(/^---\n([\s\S]*?)\n---/)?.[1] ?? "";
      if (front.match(/^name:\s*(.+)$/m)?.[1].trim() !== skill) fail(p, `front matter name must be "${skill}"`);
      if (!front.match(/^description:\s*\S/m)) fail(p, "front matter description is missing");
    }
  }
}

// Keys and tokens that must never be committed.
const secret = /\b(sk-[A-Za-z0-9_-]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|eok_[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[abp]-[A-Za-z0-9-]{20,})/;
const walk = (d) => readdirSync(path.join(root, d), { withFileTypes: true }).flatMap((e) => {
  const p = d ? `${d}/${e.name}` : e.name;
  if (e.name === ".git" || e.name === "node_modules") return [];
  return e.isDirectory() ? walk(p) : [p];
});
for (const p of walk("")) {
  if (!/\.(md|json|ya?ml|mjs|js|ts|py|txt)$/.test(p)) continue;
  const m = read(p).match(secret);
  if (m) fail(p, `looks like a secret (${m[0].slice(0, 8)}…)`);
}

if (errors.length) {
  console.error(`${errors.length} problem(s):\n  ${errors.join("\n  ")}`);
  process.exit(1);
}
console.log(`OK: ${market?.plugins?.length ?? 0} plugin(s) checked.`);
