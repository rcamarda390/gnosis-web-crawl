---
title: "codeburn-repo README: Works with 42 tools (cont. 5)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use codeburn-repo README: Works with 42 tools (cont. 5)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-readme.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-5.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-7.md
---

# codeburn-repo README

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/README.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use codeburn-repo README: Works with 42 tools (cont. 5).

## Works with 42 tools (cont. 5)

[Amp](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-amp.md) &middot; [Antigravity](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-antigravity.md) &middot; [Claude Code](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-claude.md) &middot; [Cline](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cline.md) &middot; [Cline CLI](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cline-cli.md) &middot; [Codebuff](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codebuff.md) &middot; [Codex](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codex.md) &middot;
[CodeWhale](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codewhale.md) &middot; [Command Code](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-command-code.md) &middot; [Copilot](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md) &middot; [Crush](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-crush.md) &middot; [Cursor](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor.md) &middot; [Cursor Agent](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor-agent.md) &middot; [DeepSeek Harness](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-dsh.md) &middot;
[Devin](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-devin.md) &middot; [Droid](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-droid.md) &middot; [Forge](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-forge.md) &middot; [Gemini CLI](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-gemini.md) &middot; [Goose](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-goose.md) &middot; [Grok Bot](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-grokbot.md) &middot;
[Grok Build](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-grok.md) &middot; [Hermes Agent](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-hermes.md) &middot; [IBM Bob](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-ibm-bob.md) &middot; [KiloCode](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-kilo-code.md) &middot; [Kimi](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-kimi.md) &middot; [Kimi Code](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-kimicode.md) &middot;
[Kiro](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-kiro.md) &middot; [LingTai TUI](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-lingtai-tui.md) &middot; [Mistral Vibe](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-mistral-vibe.md) &middot; [Mux](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-mux.md) &middot; [OMP](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-omp.md) &middot; [Open Design](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-open-design.md) &middot;
[OpenClaude](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-openclaude.md) &middot; [OpenClaw](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-openclaw.md) &middot; [OpenCode](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-opencode.md) &middot; [Pi](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-pi.md) &middot; [Qwen](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-qwen.md) &middot; [Quick Desktop](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-quickdesk.md) &middot;
[Warp](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-warp.md) &middot; [ZCode](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-zcode.md) &middot; [Zed](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-zed.md) &middot; [Zerostack](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-zerostack.md)

## Works with 42 tools (cont. 6)

CodeBurn also reads the [Vercel AI Gateway](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-vercel-gateway.md) reporting API, which is a gateway rather than a tool, so its spend is shown on its own row and left out of your totals by default.

If several of these have sessions on disk, press <kbd>p</kbd> in the dashboard to move between them. A path that has changed is worth [an issue](https://github.com/getagentseal/codeburn/issues). Adding a tool is a single file: see src/providers/codex.ts.

</details>

## Private by design

CodeBurn reads files that are already on your disk. There is no account, no API key and no proxy in front of your agent.

Your prompts, your code and your project names stay on your computer. CodeBurn does not sit between you and your agent, so if it stopped working tomorrow your tools would not notice.

Prices come from [LiteLLM](https://github.com/BerriAI/litellm) and refresh once a day.

Everything that does leave your machine is listed in [Privacy](by-subject/codeburn/general/codeburn-privacy.md).

## Built in the open

MIT licensed. Development happens in this repo.

<p align="center"><sub>Starred by developers at</sub></p>
