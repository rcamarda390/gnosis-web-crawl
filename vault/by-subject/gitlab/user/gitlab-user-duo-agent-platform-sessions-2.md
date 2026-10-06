---
title: "Sessions: Session retention"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/sessions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Sessions: Session retention."
relates_to: ["gitlab-user-duo-agent-platform-sessions"]
---

# Sessions

> Source: https://docs.gitlab.com/user/duo_agent_platform/sessions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Sessions: Session retention.

## Session retention

Sessions are automatically deleted 30 days after the last activity.
The retention period resets each time you interact with the session.
For example, if you interact with a session every 20 days, it will never be automatically deleted.

In the IDE, you can also manually delete sessions before the 30-day retention period expires.
