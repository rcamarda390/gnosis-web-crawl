---
title: "AI Coding Cost Tracker"
category: general
audience: agent
tags: ["codeburn-site"]
source_url: https://codeburn.app/ai-coding-cost-tracker
last_reviewed: 2026-11-25
verified_against: "codeburn.app non-docs snapshot 2026-10-12"
task: "Use AI Coding Cost Tracker."
relates_to:
---

# AI Coding Cost Tracker

> Source: https://codeburn.app/ai-coding-cost-tracker · Verified against: codeburn.app non-docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use AI Coding Cost Tracker.

CodeBurn is a free, open-source, local AI coding cost tracker. Run npx codeburnand it reads the session files your AI coding tools already write to disk, then shows your token usage and cost across 42 tools, broken down by model, project, and task. Nothing is uploaded; there is no account.

## Why track AI coding cost

Agentic coding burns tokens fast, and the bill is one number with no breakdown. CodeBurn turns that into a clear picture: which model, which project, and which kind of work, writing code versus delegation, exploration, and debugging, is actually eating your spend.

## Works with the tools you use

Claude Code, Cursor, Codex, Copilot, Gemini, Cline, Aider-class CLIs and more, all in one view. See the full [list of supported tools](by-subject/codeburn/general/codeburn-providers.md).

## By the tool you use most

[Claude Code cost tracker](by-subject/codeburn-site/general/codeburn-site-claude-code-cost-tracker.md) · [Cursor usage tracker](by-subject/codeburn-site/general/codeburn-site-cursor-usage.md) · [Codex usage tracker](by-subject/codeburn-site/general/codeburn-site-codex-usage.md)

## How it works

CodeBurn parses the local logs each tool keeps, applies correct per-model and cache pricing, and reports the API-equivalent cost, so even on flat subscriptions you can see what your usage is really worth. Available as a CLI, a macOS menu bar app, and a local web dashboard.
