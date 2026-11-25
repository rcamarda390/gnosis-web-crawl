---
title: "Changelog: Fixed"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-2.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-4.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed.

## Fixed

- Codex history stored compressed is counted again. Codex moves older rollouts to rollout-*.jsonl.zst, which CodeBurn skipped, so most Codex history was missing; on one machine reports went from 3 sessions to 1,358. A session in both forms counts once, a damaged file prints a warning, and settled days pick up the recovered usage after the update.
- Codex web search, tool search and image generation show in the tool breakdown as WebSearch, ToolSearch and ImageGeneration, counted once across status updates and fork replays. Cost does not change.
- Codex requests on the ultrafast service tier are priced at the ultrafast rates (6x the base rate on gpt-6-astra and gpt-6.1-sol) instead of standard.
- Text that only mentions a tool no longer becomes a tool call. In Codex, mcp-cli ... call <server> <tool> counts only when mcp-cli is the command being run, not inside a commit message, an echo or a comment. In Kiro, tool names come from the structured tool fields only, not from markup inside file contents or command output. Both fixes also keep such names out of sync, and cached sessions re-parse once. Thanks @Enclavet.
- Copilot agent requests in VS Code chat count every model call. Copilot Chat 0.69 keeps only the last call of an agent request in its metadata, so CodeBurn showed a fraction of the output and cost. It now reads the request's totals (all calls, with the cache split when VS Code records it), and a request that records GitHub's credits costs exactly that bill (1 credit = $0.01) in reports and plan credits. A chat session that also ran on the agent host is counted once, from the agent host. In Copilot plan credits each chat request is rated on its own. Past Copilot days re-derive once after the update.
- Copilot showed claude-sonnet-4-6 as "Sonnet 4" instead of "Sonnet 4.6".

## Fixed (cont. 1)

- Copilot OTel spans billed cached tokens twice. VS Code Copilot Chat writes a span's input tokens as the full prompt, cache included, and CodeBurn priced that input and the cache again on top. The cache is now subtracted before pricing. Only installs with github.copilot.chat.otel.enabled are affected; cached calls re-parse once after the update, and calls whose spans the extension already pruned keep their old figure.
- Warp conversations use Warp's billed cost again. Warp 0.2026.10 replaced the cost field CodeBurn read, so conversations without streamed charges fell back to the credits estimate. The new billed figure is read, and settled days re-price.
- Day token totals no longer grow with each cache upgrade. A day holding a session total with tokens but no calls (Hermes, Copilot) had those tokens added again on every cache upgrade. Caches already inflated heal on load. Calls and cost were never affected.
- Today shows exact session counts in the headline, provider and project totals instead of marking them partial. Closes #1785. Thanks @ozymandiashh.
- The desktop Overview no longer crashes when a refresh or period switch adds or removes the ~ on a total. Closes #1760. Thanks @ozymandiashh.
- Claude Code messages that call several tools in parallel keep every call. Only the last tool call of such a message was counted, so tool, MCP and shell breakdowns and the turn categories missed most of them; on one day 1,172 of 1,589 tool calls were missing. Calls, tokens and cost do not change. Thanks @kimlj.
- Claude Code on Windows: the PowerShell tool counts as a shell tool, so its commands reach the shell breakdown and turns classify as testing, git or build like Bash turns. Thanks @hasanAbbas2004.
- Claude Code thinking tokens appear in the reasoning breakdown. They were shown as 0. Thinking already bills inside output tokens, so cost does not change.
