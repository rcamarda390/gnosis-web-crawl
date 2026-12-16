---
title: "Agents in sandboxes: Daytona"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/sandboxes.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Agents in sandboxes: Daytona."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes-2.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes-4.md
---

# Agents in sandboxes

> Source: https://www.agent-memory.dev/docs/guides/sandboxes.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agents in sandboxes: Daytona.

## Daytona

\* \*\*Node.js.\*\* The default snapshots include Node.js. Daytona's declarative builder has an example that installs Node.js 20. See [Snapshots](https://www.daytona.io/docs/en/snapshots) and [Declarative builder](https://www.daytona.io/docs/en/declarative-builder).
\* \*\*Network.\*\* The default depends on your organization's tier. On tiers that allow it, set domainAllowList to your memory server's domain. An allow list also blocks npm, GitHub, and PyPI unless you list them. See [Network limits](https://www.daytona.io/docs/en/network-limits).
\* \*\*Environment.\*\* Pass the variables with envVars (env\_vars in Python) when you create the sandbox. See [Sandboxes](https://www.daytona.io/docs/en/sandboxes).
\* \*\*Persistence.\*\* Sandboxes are persistent by default, and stop and start keep the filesystem. Volumes keep data independently of the sandbox lifecycle; mount one with volumes and a mountPath. See [Persistence](https://www.daytona.io/docs/en/persistence) and [Volumes](https://www.daytona.io/docs/en/volumes).

## Vercel Sandbox

\* \*\*Node.js.\*\* The default image includes Node.js LTS (24). Node.js 22, 24, and 26 images are also available. See [Images](https://vercel.com/docs/sandbox/concepts/images).
\* \*\*Network.\*\* The default policy allows all outbound traffic. A custom networkPolicy with an allow list denies everything else. See [Firewall](https://vercel.com/docs/sandbox/concepts/firewall).
\* \*\*Environment.\*\* Pass the variables with env in Sandbox.create or runCommand, not in command arguments. See the [SDK reference](https://vercel.com/docs/sandbox/sdk-reference).
\* \*\*Persistence.\*\* Sandboxes are persistent by default: the filesystem is snapshotted when the sandbox stops and restored when it resumes. See [Persistent sandboxes](https://vercel.com/docs/sandbox/concepts/persistent-sandboxes).

## Modal

\* \*\*Node.js.\*\* Load a public registry image, such as a node image with a pinned tag, with Image.from\_registry. See [Use an existing image](https://modal.com/docs/guide/existing-images).
\* \*\*Network.\*\* Sandboxes can make outbound connections to any public IP address by default. Restrict them with an outbound policy, or block the network entirely. See [Sandbox networking](https://modal.com/docs/guide/sandbox-networking).
\* \*\*Environment.\*\* Pass the variables as a secret when you create the sandbox, for example secrets=[modal.Secret.from\_dict({...})]. See [Sandboxes](https://modal.com/docs/guide/sandboxes).
\* \*\*Persistence.\*\* Sandboxes are ephemeral by default and have a default maximum lifetime of 5 minutes, which timeout raises to up to 24 hours. Persistent sandboxes, snapshots, and volumes keep data longer. See [Sandbox persistence](https://modal.com/docs/guide/sandbox-persistence).

## Fly.io Sprites

\* \*\*Node.js.\*\* Sprites come with Node.js preinstalled. Check its version with node --version before you run AgentMemory. See [Working with Sprites](https://docs.fly.io/sprites/working-with-sprites).
\* \*\*Network.\*\* Outbound traffic is unrestricted by default. A DNS-based allow list, set through the Sprites API, restricts it. See [Networking](https://docs.fly.io/sprites/concepts/networking).
\* \*\*Environment.\*\* Pass the variables to a command with sprite exec --env KEY=value. See the [CLI reference](https://docs.fly.io/sprites/cli/commands).
\* \*\*Persistence.\*\* The disk persists when a Sprite pauses; memory does not. Checkpoints save and restore a Sprite. See [Lifecycle](https://docs.fly.io/sprites/concepts/lifecycle) and [Checkpoints](https://docs.fly.io/sprites/concepts/checkpoints).
