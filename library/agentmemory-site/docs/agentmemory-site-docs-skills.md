---
title: "Skills"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/skills.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Skills."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-skills-2.md
---

# Skills

> Source: https://www.agent-memory.dev/docs/skills.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Skills.

> Every skill bundled with agentmemory, what /recap and /lesson do, and what an extracted skill is.
The agentmemory plugin bundles 18 skills in plugin/skills/. The Claude Code, Codex, and Cursor plugins install all of them. A skill is a set of instructions that the agent loads. It tells the agent which memory tools to call and how to report the result.
There are two kinds:
\* \*\*Commands (9).\*\* You invoke them by name, for example /recall auth refresh.
\* \*\*Reference skills (9).\*\* You do not invoke them. The agent loads one when the task matches its description.

## Commands

| Skill | What it does |
| - | - |
| /recall [query] | Searches past observations, sessions, and lessons about a topic with hybrid search |
| /remember [text] | Saves an insight, decision, or learning as a long-term memory with concept tags |
| /lesson [rule] | Saves a correction or rule as a lesson with a confidence score. See the /lesson section below |
| /recap [last N, today, or this week] | Summarizes recent sessions for the current project, grouped by date. See the /recap section below |
| /session-history | Shows recent sessions on this project as a timeline |
| /handoff [cwd] | Resumes the most recent session for the current folder and starts with any unanswered question |
| /forget [what] | Shows the matching memories, asks for confirmation, then deletes them |
| /commit-context [file, function, or line] | Traces a location in the code back to the agent session that made its current commit |
| /commit-history [branch=, repo=, limit=] | Lists recent git commits linked to agent sessions |

## Reference skills

| Skill | When the agent loads it |
| - | - |
| memory-discipline | At the start of a nontrivial task: recall first, save at decision points, record corrections as lessons |
| agentmemory-config | To set up or diagnose MCP, environment variables, ports, and feature flags |
| agentmemory-hooks | To explain automatic capture, or to debug missing observations |
| agentmemory-mcp-tools | To choose a memory tool or check its parameters |
| agentmemory-rest-api | To call agentmemory over HTTP when MCP is not available |
| agentmemory-agents | To install agentmemory into an agent with connect, or to fix a wrong config path |
| agentmemory-workspaces | To configure [private or team workspaces](by-subject/agentmemory-site/docs/agentmemory-site-docs-sharing.md), verify permissions and hand off work across clients |
| agentmemory-architecture | To answer how agentmemory stores and retrieves data |
| write-agentmemory-skill | To write or review a skill in the house format |

## /recap

/recap reports what happened in recent sessions of the current project. It calls memory\_sessions for the project, then memory\_recall for highlights of each session.
| Argument | Window |
| - | - |
| (none) | The last 10 sessions |
| last 5 or 5 | The most recent 5 sessions |
| today | Sessions from the current local date |
| this week | The last 7 days |
The output groups sessions by date. Each line shows the short session id, the title or first prompt, the observation count, and the status. The last line gives the totals, for example 3 sessions across 2 days, 41 observations. When the window has no sessions, /recap says so. It does not make up activity.

## /lesson

/lesson saves a rule for the agent's behavior, not a fact. It calls memory\_lesson\_save.
1. The agent rewrites your text as one rule: what to do or avoid, and why.
2. It sets context to the situation where the rule applies.
3. It sets confidence to 0.7 for a direct correction from you, or 0.5 for a pattern it noticed itself.
4. It sets project when the rule applies to one repository only.
5. It shows the saved rule, so you can reject a bad version.
When you save the same content again, the existing lesson gets stronger instead of a new copy. Lessons that are not used decay over time. Before similar work, the agent calls memory\_lesson\_recall. Results rank by confidence and recency. To remove a lesson saved in error, use memory\_lesson\_delete.
Lessons do not need an LLM provider.
