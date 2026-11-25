---
title: "archify README: Installation options"
category: general
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use archify README: Installation options."
relates_to:
  - by-subject/archify/general/archify-readme.md
  - by-subject/archify/general/archify-readme-10.md
  - by-subject/archify/general/archify-readme-12.md
---

# archify README

> Source: https://github.com/tt-a1i/archify/blob/HEAD/README.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use archify README: Installation options.

## Installation options

| Surface | Install location or method | Capability |
|---|---|---|
| Claude Code | ~/.claude/skills/ or .claude/skills/ | Full renderer + validation workflow |
| Codex CLI | ~/.agents/skills/ or .agents/skills/ | Full renderer + validation workflow |
| opencode | ~/.config/opencode/skills/, .opencode/skills/, or .agents/skills/ | Full renderer + validation workflow |
| Claude.ai | Upload archify.zip under Settings → Capabilities → Skills | Depends on Node.js access in the sandbox |
| Project Knowledge | Upload archify.zip to the project | Prompt-driven architecture fallback |
| Hermes Agent | Opt-in: hermes skills install skills-sh/tt-a1i/archify/archify -y | Community Skill-only integration; Node >=18; not a Nous official product. No telemetry. It is not a switcher target. [Details](https://github.com/tt-a1i/archify/blob/HEAD/integrations/hermes-agent/README.md). |
| DeepSeek Harness | Opt-in: dsh plugin --profile web add @tt-a1i/archify-dsh@1.2.0. Invoke: Use the archify skill to map this repository's runtime architecture. Remove: dsh plugin --profile web remove @tt-a1i/archify-dsh. | Community integration for developer-preview @deepseek-ai/dsh@0.2.2-rc.5; Node ^22.19.0 \|\| >=24.0.0; not an official DeepSeek product. No telemetry. Shell files need exact workspace paths, not Web Produced Files. [Details](https://github.com/tt-a1i/archify/blob/HEAD/integrations/deepseek-harness/README.md). |

## Reference and scope

- [Schema reference](https://github.com/tt-a1i/archify/blob/HEAD/archify/schemas/README.md) · [Skill](https://github.com/tt-a1i/archify/blob/HEAD/archify/SKILL.md) · [Examples](https://github.com/tt-a1i/archify/blob/HEAD/archify/examples/) · [Agent cookbook](by-subject/archify/docs/archify-docs-authoring-cookbook.md)
- [Changelog](https://github.com/tt-a1i/archify/blob/HEAD/CHANGELOG.md)
- [Roadmap](https://github.com/tt-a1i/archify/blob/HEAD/ROADMAP.md)
- [Generated Proof Lab](https://archify.si/gallery.html)

Automatic Mermaid parsing, hosted sharing, and WYSIWYG editing are intentionally outside the current scope. Architecture diagrams can opt into automatic placement with layout.mode: "auto". Other diagram types follow their own renderer rules. For example, Tree computes node positions from the parent relationships you define.

## Community

👋 Welcome to the Archify Community!

Connect with other users and developers, share ideas, request features, report bugs, discuss development, and help make Archify better together.

- <img src="docs/assets/community/discord.svg" alt="" width="18" /> [Discord](https://discord.gg/6xWMjgCeUq)
- <img src="docs/assets/community/wechat.svg" alt="" width="18" /> WeChat: scan the QR code below. WeChat group codes expire periodically; if this one has expired, ask for the current code through Discord or QQ.
- <img src="docs/assets/community/qq.svg" alt="" width="18" /> QQ group: 1121948602

<table>
<tr>
  <td align="center"><strong><img src="docs/assets/community/wechat.svg" alt="" width="18" /> WeChat</strong><br/><img src="docs/assets/community/wechat-qr.png" alt="Archify Official WeChat group QR code" width="300" height="300" /></td>
  <td align="center"><strong><img src="docs/assets/community/qq.svg" alt="" width="18" /> QQ</strong><br/><img src="docs/assets/community/qq-qr.png" alt="Archify Official QQ group QR code" width="300" height="300" /></td>
</tr>
</table>

<a id="official-services"></a>

## Official channels and third-party services

- Open-source project: Current source and packages built from it are available under the [Apache License 2.0](https://github.com/tt-a1i/archify/blob/HEAD/LICENSE); previously published releases retain their original licenses.
- Official website: [archify.si](https://archify.si) currently provides project information, examples, and installation guidance.
- Third-party services: Pricing, data handling, and support are determined by the respective provider. A similar name or domain does not establish an official affiliation.

## License

[Apache-2.0](https://github.com/tt-a1i/archify/blob/HEAD/LICENSE) — free to use, modify, and distribute.

Historical MIT grants remain in effect; see [NOTICE](https://github.com/tt-a1i/archify/blob/HEAD/NOTICE) and [LICENSE-MIT](https://github.com/tt-a1i/archify/blob/HEAD/LICENSE-MIT). Third-party components retain their own licenses. The software license does not change ownership of your authored content or grant general permission to use Archify trademarks.
