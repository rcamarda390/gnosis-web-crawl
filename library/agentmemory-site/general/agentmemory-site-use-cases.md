---
title: "Memory at work"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/use-cases
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Memory at work."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-use-cases-2.md
---

# Memory at work

> Source: https://www.agent-memory.dev/use-cases · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Memory at work.

Follow a login fix from Claude Code to Grok Build or Codex. Switch examples to see how a new session picks up a task, a project rule or a past decision.

[User feedback](by-subject/agentmemory-site/general/agentmemory-site-use-cases.md) [Connect your agent](by-subject/agentmemory-site/general/agentmemory-site-agents.md)

## Example sessions

Claude Code fixed a login bug on Monday. On Tuesday, another agent finds the same fix through memory\_recall.

Capture

claude-code · monday 14:02

> fix login failing after ~15 minutes

⏺ Edit(src/auth/refresh.ts)

⏺ Bash(npm test -- auth)

⎿ 41 passed

PostToolUse → agentmemory

Stored memory

AgentMemory · :3111Session tokens expire after 15 minutes. Refresh runs in src/auth/refresh.ts.Claude Code · Monday

Recall

Grok Build · tuesday 10:15

src auth refresh.ts session.ts

why does login fail after 15 minutes?

memory\_recall · 1 result

Fixed Monday in refresh.ts, from a Claude Code session. This route skips that middleware.

Search project memory for the 15-minute login timeout. Which file changed and how did we test it?

A session hook loads the project’s test command and the rule about generated files before the first prompt.

claude-code · ~/acme-api

✻ Welcome to Claude Codecwd: ~/acme-api

SessionStart · agentmemory · 3 memoriespnpm workspace. Tests run with pnpm vitest run. Never edit src/generated/, it is built from the schema.

> run the tests

⏺ Bash(pnpm vitest run)

⎿ 212 passed

Check project memory for the test command and any generated files to avoid.

Three routes are done. The handoff gives the next session a starting point and a question to settle before editing.

monday 18:40

⏺ Edit(routes/orders.ts)

⎿ 3 of 5 routes moved to refresh tokens

laptop closed. session ended.

overnight

tuesday 09:12

> /handoff

last session · monday 18:40Moving auth to refresh tokens. 3 of 5 routes done. Where should the refresh token go?

Next up is routes/billing.ts. Should I use a cookie or a header?

Summarize the last session. Which routes still need work and what decisions are open?

Save the team’s database testing rule as a lesson so the next agent can find it when working on checkout.

## Example sessions (cont. 1)

1. week 1"Never mock the database in integration tests."you correct the agent once
2. saved/lessonconfidence
3. week 3"write an integration test for checkout"similar work starts

claude-code · week 3

lesson · resurfaced before similar workNever mock the database in integration tests. Use the test container.

⏺ Write(test/checkout.test.ts)

⎿ uses the test container, no database mock

Save a project lesson to use the test container instead of a database mock in integration tests.

The commit message says “fix”. The linked session explains why the middleware refreshes tokens a minute early.

src/auth/refresh.ts

39export async function refresh(req, res, next) {

40 const token = readSession(req);

41 if (!token) return next();

42 if (expiresWithin(token, 60)) {a41c9e2 · fix

43 await rotate(token);

44 }

45 return next();

46}

/commit-context src/auth/refresh.ts:42session · monday 14:02 · claude-codeTokens expired at 15 minutes under load. Refresh moved into middleware so every route rotates early.2 failing auth tests, then 41 passing

Find the session behind src/auth/refresh.ts:42. Why does it refresh tokens early?

Import existing Claude Code transcripts from your machine so you can search past work and review it in Replay.

terminal

$npx -y @agentmemory/agentmemory@latest import-jsonl

reading ~/.claude/projects

✓ -acme-api/3f1c….jsonl

✓ -acme-api/9b07….jsonl

✓ -acme-web/41de….jsonl

✓ -infra/c2a8….jsonl

✓ -acme-api/e6f3….jsonl

past sessions are searchable and show up in the viewer's Replay tab

> "I backfilled agent memory on my past month's Cursor agent transcripts. It was surprisingly accurate. Picked up on things that I moved away from."

Peter Neyra · [source](https://www.producthunt.com/p/agent-memory-dev/how-do-you-found-agentmemory-so-far-happy-to-help?comment=5379518)

npx -y @agentmemory/agentmemory@latest import-jsonl

These sessions use sample data. Adapt the prompts to your project.

In the wild
