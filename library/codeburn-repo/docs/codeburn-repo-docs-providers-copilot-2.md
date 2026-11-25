---
title: "Copilot: Storage format (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Copilot: Storage format (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot-3.md
---

# Copilot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/copilot.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Copilot: Storage format (cont. 1).

## Storage format (cont. 1)

The fields are alternatives, never summed. copilotCredits rides as nanoAiu, exactly like the agent host's totalNanoAiu, so plan credits for these requests are exact, and it sets the request's cost to the bill (credits × $0.01, kept through the cache as a billed cost) because the last-round prompt cannot price it. Requests without copilotCredits stay priced from the tokens above. VS Code fills copilotCredits from GitHub's total_nano_aiu on the extension path, but for an agent-host turn without that figure it falls back to the agent's own _meta.cost. The saved request does not say which one it holds. VS Code 1.141 saves full requests only for local sessions, which take the total_nano_aiu path, so the figure is treated as the bill; a saved request from the fallback would be priced as if it were.

A chat session that also ran on the agent host is counted once, from the agent host. At serve time, a journal request is left out when a session with exactly the same id has billed usage on the agent-host side: a session-state events.jsonl call with tokens or nanoAiu, or a session-store row. A session-state file with no usage yet keeps the journal. VS Code 1.141 does not save agent-host sessions as full journals (only an index entry), so this guards a shape not seen on real data.

In plan credits, a chat-session request is rated on its own: a request with copilotCredits counts as exact, one without keeps its token estimate, so a session spanning the Copilot Chat 0.69 upgrade is not billed whole. sessionCopilotCredits is a running session total and is not read. result.metadata.summaries[] holds only compaction text (toolCallRoundId, text); compaction usage reaches the request's own usage fields, so it adds nothing. Input-only and credits-only requests count; rows without reported usage remain skipped rather than estimated from text.

## VS Code agent host (Copilot CLI engine)

Current VS Code runs Copilot Chat's agent through the Copilot CLI engine. Its
sessions land in ~/.copilot/session-state/<sessionId>/events.jsonl like CLI
sessions (workspace.yaml says client_name: vscode-agent-host; its cwd
names the project), and write no assistant_usage_events rows. Copilot CLI
1.0.8x writes the same shape.
