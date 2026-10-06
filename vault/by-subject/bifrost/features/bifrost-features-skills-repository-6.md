---
title: "Skills Repository: Claude Desktop and Cowork (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Skills Repository: Claude Desktop and Cowork (cont. 1)."
relates_to: ["bifrost-features-skills-repository", "bifrost-features-skills-repository-5", "bifrost-features-skills-repository-7"]
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Skills Repository: Claude Desktop and Cowork (cont. 1).

## Claude Desktop and Cowork (cont. 1)

<Frame>
  <img src="https://mintcdn.com/bifrost/N_f4tNmUrEDr6I5O/media/skills-repository/claude-desktop-installed-skill.png?fit=max&auto=format&n=N_f4tNmUrEDr6I5O&q=85&s=8a7f1f92dac87064ca31bc27c6407928" alt="Claude Desktop showing an installed and enabled Bifrost plugin" width="1774" height="512" data-path="media/skills-repository/claude-desktop-installed-skill.png" />
</Frame>

8. Start a new chat or Cowork task, type `/`, then select the skill command.

<Frame>
  <img src="https://mintcdn.com/bifrost/N_f4tNmUrEDr6I5O/media/skills-repository/claude-desktop-skill-command.png?fit=max&auto=format&n=N_f4tNmUrEDr6I5O&q=85&s=6163c6fa755ef6d8d177c9ac6ecd3579" alt="Claude Desktop slash command menu showing an installed Bifrost skill" width="1588" height="238" data-path="media/skills-repository/claude-desktop-skill-command.png" />
</Frame>

<Note>
  This flow adds a personal marketplace. Organization-managed plugin marketplaces use Anthropic's GitHub integration and do not accept an arbitrary Bifrost Git URL.
</Note>

## Claude Code

```bash theme={null}
claude plugin marketplace add <your-bifrost-url>/api/skills/serve/claude-code/.claude-plugin/marketplace.json
```

## Codex

```bash theme={null}
codex plugin marketplace add <your-bifrost-url>/api/skills/serve/codex
```

<Note>
  The marketplace install flow requires the `git` binary on the Bifrost server. If Git is unavailable, the dashboard disables marketplace registration and explains that Bifrost must be restarted after Git is installed.
</Note>

## Install skills from the marketplace

After registration, each skill appears as its own plugin using the name:

```text theme={null}
bifrost-{skill-name}
```

For example, a skill named `review-migrations` is exposed as:

```text theme={null}
bifrost-review-migrations
```

Claude Desktop, Cowork, and Claude Code show each Bifrost skill as a separate installable plugin after the marketplace is registered.

<Frame>
  <img src="https://mintcdn.com/bifrost/z_smvk2Od732bRg1/media/skills-repository/claude-code-skill-plugin.png?fit=max&auto=format&n=z_smvk2Od732bRg1&q=85&s=d1a5091b50d5be804c548945a53eb4aa" alt="Claude Code showing individual Bifrost skill plugins" width="1264" height="942" data-path="media/skills-repository/claude-code-skill-plugin.png" />
</Frame>

Codex exposes the same plugins through its CLI flow.

<Frame>
  <img src="https://mintcdn.com/bifrost/z_smvk2Od732bRg1/media/skills-repository/codex-cli-skill-plugin.png?fit=max&auto=format&n=z_smvk2Od732bRg1&q=85&s=1b8055fa9fd70bc8de539c12d349fa20" alt="Codex CLI showing individual Bifrost skill plugins" width="1634" height="856" data-path="media/skills-repository/codex-cli-skill-plugin.png" />
</Frame>

If you use the Codex desktop app, the registered marketplace appears there too, with the same individual skills available to install.

<Frame>
  <img src="https://mintcdn.com/bifrost/z_smvk2Od732bRg1/media/skills-repository/codex-desktop-skill-plugin.png?fit=max&auto=format&n=z_smvk2Od732bRg1&q=85&s=76b88e67e8f349239770381a3a21696c" alt="Codex desktop app showing individual Bifrost skill plugins" width="3160" height="2034" data-path="media/skills-repository/codex-desktop-skill-plugin.png" />
</Frame>
