---
title: "Skills: Step 4: Use the skill"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/skills.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Skills: Step 4: Use the skill."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-skills.md
---

# Skills

> Source: https://tailscale.com/docs/aperture/skills.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Skills: Step 4: Use the skill.

## Step 4: Use the skill

In Chat, type / at the start of a message or $ anywhere in a message, then select the skill. The model can also load a skill on its own when its description matches the task.

In an agent connected to Aperture over MCP, your personal skills and the library skills you added are available without further setup. Agents that support skills over MCP list and load them. Built-in skills are available only in Chat.

## Common scenarios

The following guides cover tasks for users and administrators:

* [Use skills][docs-use-skills]: Find and add library skills, create personal skills, and use skills in Chat and in agents.
* [Manage skills][docs-manage-skills]: Add sources and collections, review updates, control who can discover skills, and monitor adoption.

## Resources

* [System connectors][docs-system-connectors]: The skill tools that agents and Chat use to list, inspect, and manage skills.
* [How grants work][docs-how-grants-work]: How Aperture evaluates grants, including the skills and enable_skill_authoring fields.
* [Chat sandbox][docs-chat-sandbox]: The isolated environment that skills such as Skill Creator use to run code.
* [Chat interface reference][docs-chat-reference]: The controls on the Chat Skills page.

## Limitations

Skills have the following limitations:

* Tagged devices can't use skills, even when a grant names their tag.
* Private repositories work only on github.com. An administrator connects GitHub in Chat to add one. Private sources are always reviewed, and Aperture checks them for updates only when an administrator selects Check for updates.
* Agents receive library and personal skills only if they support skills over MCP or MCP resources. Built-in skills are available only in Chat.
* Grants can only add access to skills. You can't use a grant to hide a skill that another grant makes visible.

[docs-chat-reference]: /docs/aperture/reference/chat#skills

[docs-chat-sandbox]: /docs/aperture/chat-sandbox

[docs-chat]: /docs/aperture/chat

[docs-get-started]: /docs/aperture/get-started

[docs-how-grants-work]: /docs/aperture/how-grants-work

[docs-manage-skills]: /docs/aperture/how-to/manage-skills

[docs-set-up-admin-access]: /docs/aperture/how-to/set-up-admin-access

[docs-system-connectors]: /docs/aperture/connectors/system-connectors#skill-tools

[docs-use-skills]: /docs/aperture/how-to/use-skills

[docs-use-your-tools]: /docs/aperture/use-your-tools
