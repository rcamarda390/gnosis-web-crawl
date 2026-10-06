---
title: "Failure Learning: Architecture"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/failure-learning.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Failure Learning: Architecture."
relates_to: ["headroom-docs-content-docs-failure-learning"]
---

# Failure Learning

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/failure-learning.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Failure Learning: Architecture.

## Architecture

The system is built with an adapter pattern so it can support multiple agent systems:

- **Scanners** read tool-specific log formats (e.g., `~/.claude/projects/*.jsonl`) and produce normalized `ToolCall` sequences
- **Analyzers** work on `ToolCall` data -- same analysis logic for any agent system
- **Writers** output to tool-specific context injection mechanisms (e.g., CLAUDE.md)

To add support for a new agent (e.g., Cursor), you write a Scanner that reads its log format and a Writer that outputs to `.cursorrules`. The analyzers stay the same.

## CLI Reference

```bash
headroom learn [OPTIONS]

Options:
  --project PATH    Project directory to analyze (default: current directory)
  --all             Analyze all discovered projects
  --apply           Write recommendations (default: dry-run)
  --target TEXT     Context file to write to, Claude Code only (default:
                    CLAUDE.local.md). Relative to project root, or absolute.
  --agent TEXT      Agent to analyze (e.g. claude, codex, gemini, opencode)
  --model TEXT      LLM model to use for analysis
  --workers INT     Number of parallel workers
```

## Real-World Results

<Callout type="warning" title="Figures removed">
  A prior version of this page cited specific counts (tool calls analyzed,
  failure rate, corrections extracted) for a real run. We could not trace
  those numbers to a committed benchmark, test, or dataset in this repo, and
  they appear to have been copied from `wiki/learn.md` rather than measured
  independently -- so we removed them rather than publish an unverifiable
  figure. Run `headroom learn` (dry-run by default) on your own session
  history to see real counts for your project.
</Callout>
