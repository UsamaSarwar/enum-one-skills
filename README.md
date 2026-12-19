<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg">
  <img alt="MCP Marketplace by Usama Sarwar: MCP servers, plugins and agent skills for any AI app" src=".github/assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href=".claude-plugin/marketplace.json"><img alt="Plugins" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FUsamaSarwar%2Fmcp%2Fmain%2F.claude-plugin%2Fmarketplace.json&query=%24.plugins.length&label=plugins&color=8A60F0&style=flat-square"></a>
  <img alt="Works with any MCP client" src="https://img.shields.io/badge/works%20with-any%20MCP%20client-606EF5?style=flat-square">
  <img alt="Claude Code plugins" src="https://img.shields.io/badge/Claude%20Code-plugins-8A60F0?style=flat-square">
  <img alt="Agent skills" src="https://img.shields.io/badge/agent-skills-8A60F0?style=flat-square">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-3f3f46?style=flat-square"></a>
  <a href="CONTRIBUTING.md"><img alt="Pull requests welcome" src="https://img.shields.io/badge/PRs-welcome-22c55e?style=flat-square"></a>
</p>

<p align="center">
  <a href="https://mcp.usama.dev"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/website-dark.svg"><img src=".github/assets/buttons/website-light.svg" height="40" alt="Website"></picture></a>
  <a href="#quick-start"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/quick-start-dark.svg"><img src=".github/assets/buttons/quick-start-light.svg" height="40" alt="Quick start"></picture></a>
  <a href="#plugins"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/plugins-dark.svg"><img src=".github/assets/buttons/plugins-light.svg" height="40" alt="Plugins"></picture></a>
  <a href="CONTRIBUTING.md"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/contributing-dark.svg"><img src=".github/assets/buttons/contributing-light.svg" height="40" alt="Contributing"></picture></a>
  <a href="#contact"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/contact-dark.svg"><img src=".github/assets/buttons/contact-light.svg" height="40" alt="Contact"></picture></a>
</p>

<br>

<h2 id="quick-start"><img src=".github/assets/icons/rocket.svg" width="22" height="22" align="absmiddle" alt=""> Quick start</h2>

Every plugin works with any AI app that speaks the [Model Context Protocol](https://modelcontextprotocol.io). Pick the way that fits yours:

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/any-client-dark.svg"><img src=".github/assets/cards/any-client-light.svg" width="32%" alt="Any MCP client: add the server address as a custom connector, then sign in"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/claude-code-dark.svg"><img src=".github/assets/cards/claude-code-light.svg" width="32%" alt="Claude Code: add this marketplace once, then install with /plugin install"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/any-agent-dark.svg"><img src=".github/assets/cards/any-agent-light.svg" width="32%" alt="Any agent: add a plugin's skills with npx skills"></picture>
</p>

```
# Claude Code
/plugin marketplace add UsamaSarwar/mcp
/plugin install <plugin>@usamasarwar-mcp

# Skills for any agent
npx skills add https://github.com/UsamaSarwar/mcp/tree/main/<plugin>
```

<h2 id="plugins"><img src=".github/assets/icons/blocks.svg" width="22" height="22" align="absmiddle" alt=""> Plugins</h2>

<a href="enum-one/"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/plugins/enum-one-dark.svg"><img src=".github/assets/plugins/enum-one-light.svg" width="100%" alt="ENUM One: the Customer & Revenue Operating System by Enum Digital, inside any AI app or agent"></picture></a>

```text
https://one.enumdigital.com/api/mcp
```

```text
/plugin install enum-one@usamasarwar-mcp
```

<p>
  <a href="enum-one/"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/folder-dark.svg"><img src=".github/assets/buttons/folder-light.svg" height="34" alt="Folder"></picture></a>
  <a href="https://one.enumdigital.com/docs/mcp"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/docs-dark.svg"><img src=".github/assets/buttons/docs-light.svg" height="34" alt="Docs"></picture></a>
</p>

<sub>More plugins are on the way. Each one gets its own folder, its logo and a card here.</sub>

<h2 id="whats-in-a-plugin"><img src=".github/assets/icons/package.svg" width="22" height="22" align="absmiddle" alt=""> What's in a plugin</h2>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/mcp-server-dark.svg"><img src=".github/assets/cards/mcp-server-light.svg" width="48%" alt="MCP server: a remote server any AI app connects to, plus a .mcp.json for Claude Code"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/agent-skills-dark.svg"><img src=".github/assets/cards/agent-skills-light.svg" width="48%" alt="Agent skills: one SKILL.md per area"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/one-line-install-dark.svg"><img src=".github/assets/cards/one-line-install-light.svg" width="48%" alt="One-line install: a server address, a Claude Code plugin and a skills folder"></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/logo-and-docs-dark.svg"><img src=".github/assets/cards/logo-and-docs-light.svg" width="48%" alt="Logo and docs: a README with install steps and skills, and the logo in assets/"></picture>
</p>

<h2 id="repository-layout"><img src=".github/assets/icons/folder-tree.svg" width="22" height="22" align="absmiddle" alt=""> Repository layout</h2>

```
.claude-plugin/marketplace.json     the marketplace: one entry per plugin folder
<plugin>/
├── .claude-plugin/plugin.json      name, version, description
├── .mcp.json                       the tool's MCP server
├── assets/logo.svg                 the logo shown in the docs
├── skills/<skill>/SKILL.md         one folder per skill
├── README.md
└── LICENSE                         optional; the root LICENSE applies otherwise
```

<h2 id="community"><img src=".github/assets/icons/users.svg" width="22" height="22" align="absmiddle" alt=""> Community</h2>

<p align="center">
  <a href="CONTRIBUTING.md"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/contributing-dark.svg"><img src=".github/assets/cards/contributing-light.svg" width="32%" alt="Contributing: report a bug, suggest a skill or add a new plugin"></picture></a>
  <a href="SECURITY.md"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/security-dark.svg"><img src=".github/assets/cards/security-light.svg" width="32%" alt="Security: report vulnerabilities privately"></picture></a>
  <a href="CODE_OF_CONDUCT.md"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/cards/code-of-conduct-dark.svg"><img src=".github/assets/cards/code-of-conduct-light.svg" width="32%" alt="Code of conduct: be kind, assume good intent"></picture></a>
</p>

<h2 id="license"><img src=".github/assets/icons/scale.svg" width="22" height="22" align="absmiddle" alt=""> License</h2>

[MIT](LICENSE), unless a plugin's folder has its own LICENSE. Each tool's name and logo belong to its owner: ENUM One and its logo belong to Enum Digital. Icons are from [Lucide](https://lucide.dev) ([ISC](.github/assets/LUCIDE-LICENSE)).

<br>

<h2 id="contact"><img src=".github/assets/icons/users.svg" width="22" height="22" align="absmiddle" alt=""> Contact</h2>

MCP Marketplace is an independent project by **Usama Sarwar**.

<p>
  <a href="mailto:contact@usama.dev"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/email-dark.svg"><img src=".github/assets/buttons/email-light.svg" height="34" alt="Email contact@usama.dev"></picture></a>
  <a href="https://wa.me/923100007773"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/whatsapp-dark.svg"><img src=".github/assets/buttons/whatsapp-light.svg" height="34" alt="WhatsApp @UsamaSarwar"></picture></a>
  <a href="https://www.usama.dev"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/usama-dev-dark.svg"><img src=".github/assets/buttons/usama-dev-light.svg" height="34" alt="Website www.usama.dev"></picture></a>
  <a href="https://github.com/UsamaSarwar"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/github-dark.svg"><img src=".github/assets/buttons/github-light.svg" height="34" alt="GitHub @UsamaSarwar"></picture></a>
</p>

For a problem with a plugin, please [open an issue](https://github.com/UsamaSarwar/mcp/issues/new/choose) so others can find the answer too. Security problems go through [SECURITY.md](SECURITY.md).

<br>

<p align="center"><sub>Built and maintained by <a href="https://www.usama.dev">Usama Sarwar</a> · <a href="https://mcp.usama.dev">mcp.usama.dev</a></sub></p>
