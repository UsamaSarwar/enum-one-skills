<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/header-security-dark.svg">
  <img alt="Security: how to report a vulnerability privately, and what's in scope" src=".github/assets/header-security-light.svg" width="100%">
</picture>

<h2 id="reporting"><img src=".github/assets/icons/lock.svg" width="22" height="22" align="absmiddle" alt=""> Reporting a vulnerability</h2>

> [!IMPORTANT]
> Please don't open a public issue for a security problem.

Report it privately on GitHub, or by email:

<p>
  <a href="https://github.com/UsamaSarwar/mcp/security/advisories/new"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/report-vulnerability-dark.svg"><img src=".github/assets/buttons/report-vulnerability-light.svg" height="40" alt="Report a vulnerability"></picture></a>
  <a href="mailto:contact@usama.dev"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/buttons/email-dark.svg"><img src=".github/assets/buttons/email-light.svg" height="40" alt="Email contact@usama.dev"></picture></a>
</p>

Include:

- the plugin's folder,
- what you found and how to reproduce it,
- what it could let someone do.

Problems in a tool's own service, such as the ENUM One app or its MCP server at `one.enumdigital.com`, can go to the same place and will be passed on to that tool's team.

<h2 id="what-happens-next"><img src=".github/assets/icons/circle-check.svg" width="22" height="22" align="absmiddle" alt=""> What happens next</h2>

| Step | When |
|---|---|
| We confirm we got your report | within 5 working days |
| We tell you whether it's confirmed and how we'll fix it | after we've reproduced it |
| We release the fix and credit you, if you'd like | as soon as the fix ships |

Please give us a chance to fix the problem before you talk about it in public.

<h2 id="scope"><img src=".github/assets/icons/shield-check.svg" width="22" height="22" align="absmiddle" alt=""> Scope</h2>

| In scope | Out of scope |
|---|---|
| The plugins, skills and MCP configuration in this repo | Problems that need a stolen device or account |
| Skill instructions that could make an agent leak data or act without the person's confirmation | Reports from automated scanners with no working example |
| | Rate limits, spam or social engineering |

<h2 id="supported-versions"><img src=".github/assets/icons/package.svg" width="22" height="22" align="absmiddle" alt=""> Supported versions</h2>

Only the latest version of each plugin gets fixes. Update with `/plugin marketplace update usamasarwar-mcp`.
