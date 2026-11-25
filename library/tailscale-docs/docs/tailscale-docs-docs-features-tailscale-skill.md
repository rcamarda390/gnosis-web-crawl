---
title: "Tailscale skill for coding agents"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-skill.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale skill for coding agents."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-skill-2.md
---

# Tailscale skill for coding agents

> Source: https://tailscale.com/docs/features/tailscale-skill.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale skill for coding agents.

Last validated Jul 24, 2026

> Note: The Tailscale skill is currently in alpha.

The Tailscale skill supplies coding agents with Tailscale reference material so they can help you configure your [tailnet][docs-tailnet] and build applications that use Tailscale. Instead of pasting documentation into your agent's context for each request, you install the skill once and the agent draws on it when a request involves Tailscale.

The skill follows the Agent Skills standard, so it works with Claude Code, Cursor, OpenCode, OpenAI Codex, Pi, and other agents that support the standard. It covers core connectivity features, connectivity diagnostics, file sharing, containers and Kubernetes, enterprise deployment, session recording, [Aperture][docs-aperture], the Tailscale CLI, the Tailscale API, and Go application development with [tsnet][docs-tsnet].

> Warning:
>
> The Tailscale skill is an alpha release and is not supported. Treat what your agent produces as a starting point rather than a finished configuration. Verify commands, policy syntax, and configuration values against this documentation before you apply them to a production tailnet.

## Use cases

The skill helps when you want an agent to work with Tailscale rather than explain it to you. Common use cases include:

* Configure tailnet features: Set up an [exit node][docs-exit-nodes], a [subnet router][docs-subnet-routers], or [Tailscale SSH][docs-tailscale-ssh] without switching between your editor and the documentation.
* Author policy changes: Draft [tailnet policy file][docs-tailnet-policy-file] grants, tags, and tests for review.
* Build with Tailscale: Write Go applications that embed Tailscale with tsnet, or scripts that call the [Tailscale API][docs-api].
* Deploy in containers: Configure the [Kubernetes operator][docs-k8s-operator] or run Tailscale in [containers][docs-containers].
* Diagnose connectivity: Interpret tailscale status and tailscale netcheck output when a connection is not behaving as expected.

## Prerequisites

Before you install the skill, make sure you have:

* A coding agent that supports the Agent Skills standard, such as Claude Code, Cursor, OpenCode, OpenAI Codex, or Pi.
* Node.js installed, which provides the npx command used to install the skill.

## Get started

Install the skill from its repository:

```shell
npx skills add https://github.com/tailscale/tailscale-skill
```

The command installs the skill into your agent's skills directory. Restart your agent if it does not pick up new skills automatically.

If you would rather not use the skills command, install the skill manually. The repository holds the skill in a skills/tailscale subdirectory, so clone the repository and then copy that subdirectory into your agent's skills directory. The following example uses the Claude Code directory. Change the target directory if you use a different agent:

```shell
git clone https://github.com/tailscale/tailscale-skill.git
cp -r tailscale-skill/skills/tailscale ~/.claude/skills/tailscale
```

Copy the skills/tailscale directory itself rather than the repository root. An agent finds a skill by reading a SKILL.md file at the top level of a directory in its skills directory, and the repository root does not have one.

Keeping a manually installed skill current is your responsibility. Pull the repository and copy the directory again to pick up changes.

After the skill is installed, you can call it two ways:

* Explicit: Start your request with /tailscale. The agent loads the skill for that request.
* Implicit: Ask a question about Tailscale in conversation. Whether the agent loads the skill varies between agents and between requests.

Use the explicit form when you want to be certain the agent uses the skill.
