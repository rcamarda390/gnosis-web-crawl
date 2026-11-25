# Handoff: do global instructions carry to cloud + GitHub session?

Goal: user wants same instructions in Windows Claude Code app AND in cloud session on GitHub repo rcamarda390/gnosis-web-crawl (private, branch main).

Finding (cloud/GitHub-side check, done):
- Repo has NO CLAUDE.md, NO AGENTS.md, NO RTK.md.
- Repo has: .claude/settings.json (only addy-agent-skills marketplace + agent-skills plugin enabled), .claude/skills/ (idea-refine, interview-me, planning-and-task-breakdown, vendored), agent-rules/gnosis-mcp.md (Cline rules), SKILL.md (doc-vault-sync).
- So none of the user's global rules exist in repo. Cloud VM does not read C:\Users\robc3\.claude\.

Local global rules to compare (C:\Users\robc3\.claude\CLAUDE.md):
- Working style: lead with result, copyable fenced blocks, AskUserQuestion one at a time, confirm risky actions, never commit/push w/o OK, secrets via env vars.
- agentmemory MCP (Docker :3111), project scoping, memory-discipline.
- task-observer session-start protocol.
- @RTK.md (C:\Users\robc3\.claude\RTK.md) command-output rules.
- Project: C:\projects\Tooling\CLAUDE.md -> AGENTS.md.

Task for Windows desktop Claude session. Answer each, facts only:
1. List which of these you can see right now: ~/.claude/CLAUDE.md, ~/.claude/RTK.md, project CLAUDE.md/AGENTS.md. Quote first line of each.
2. Confirm which of these load when session is connected to GitHub repo rcamarda390/gnosis-web-crawl (cloud/remote session). Give evidence (session start context), not guess.
3. Does claude.ai "personal preferences" / user-level setting reach Claude Code cloud sessions? Evidence only; say "unverified" if unsure.
4. Which local-only deps (agentmemory :3111, Docker, Bifrost, RTK hooks) are unavailable in cloud VM.

Constraints: no secrets. No push/commit without user OK. Ask user one question at a time, >=2 options, via AskUserQuestion.

Open question for user after answers: commit CLAUDE.md (portable subset: working style) into gnosis-web-crawl repo root? Local-only parts (agentmemory, RTK, task-observer paths) excluded.
