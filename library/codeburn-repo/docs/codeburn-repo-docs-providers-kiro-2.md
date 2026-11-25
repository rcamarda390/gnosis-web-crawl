---
title: "Kiro: Quirks"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/kiro.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Kiro: Quirks."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-kiro.md
---

# Kiro

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/kiro.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Kiro: Quirks.

## Quirks

- Workspace hash resolution is non-trivial. The parser tries workspace.json first; if that fails, it base64-decodes the directory name to recover the workspace path.
- Model ID normalization. Kiro stores models like claude-1.2; the parser rewrites the dot to a hyphen so they match claude-1-2 in the pricing snapshot. Add new versions here when Kiro ships them.
- Tool name extraction accepts text and structured calls. Kiro can embed tool calls inside message text as <tool_use><name>...</name> or expose structured toolCalls / tool_calls / tools entries.
- Token counts are estimated via char count (CHARS_PER_TOKEN = 4).
- Credits are the cost source; tokens stay estimated. Kiro bills in credits ($20/mo for 1,000; overage $0.04/credit). CLI (metering_usage), v1 executions (usageSummary[].usage), and v2 (usage_summary.promptTurnSummaries[].usage) turns record real credits, converted to USD at USD_PER_KIRO_CREDIT = 0.04 (the public overage rate — the same never-understate approach as Codebuff). Turns without credit data fall back to token-estimated cost (costIsEstimated: true); legacy .chat and workspace-session records carry no usage data, so they are always token-estimated. Note: an earlier CLI implementation summed credit values directly as dollars, overstating cost 25×. Token *counts* remain char-estimated everywhere (input undercounts: only visible transcript text is seen, not the full resent context; v2's session_metadata.contextUsage.usagePercentage × context window is a better input proxy if ever needed). v2 does keep the real modelId, so unlike the v1 execution-file path it is not mislabeled kiro-auto.

## Quirks (cont. 1)

- Cost is frozen at parse time. Kiro is on the costUSD pass-through allowlist in providerCallToCachedCall (alongside mistral-vibe, devin, hermes, …), so its credit-based cost survives the session cache instead of being re-priced from estimated tokens — token re-pricing understated/overstated real kiro spend by up to 16× per model. The tradeoff, shared with all allowlisted providers: codeburn price-override and model-alias do not affect kiro dollar amounts (token *counts* are unaffected). Historical caches from before this change re-parse via the CACHE_VERSION bump to 5.
- projectPath for git attribution. The parser now records the session's working directory as projectPath (CLI meta.cwd, v2 workspacePaths[0], workspace sessions' workspaceDirectory), which sync attribution needs to resolve the git repo. The project-path-v1 parse-version bump re-parses cached kiro history once; sessions in linked git worktrees now group under the main repo.

## When fixing a bug here

1. If the bug is "wrong workspace", check the base64 fallback path. Some users name their workspaces with characters that are not valid base64.
2. If the bug is "missing model in pricing", add the model to the normalization map and verify against tests/providers/kiro.test.ts.
3. If the bug is "tools missing", check both text-envelope extraction and structured tool-call extraction. Kiro changes its envelope occasionally.
