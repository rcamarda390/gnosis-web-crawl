---
title: "Atlassian Bamboo: Troubleshooting"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/bamboo
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Atlassian Bamboo: Troubleshooting."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-bamboo.md
---

# Atlassian Bamboo

> Source: https://docs.gitlab.com/user/project/integrations/bamboo · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Atlassian Bamboo: Troubleshooting.

## Troubleshooting

### Builds not triggered

If builds are not triggered, ensure you entered the right GitLab IP address in
Bamboo under Trigger IP addresses. Also, check the integration webhook logs for request failures.

### Advanced Atlassian Bamboo features not available in GitLab UI

Advanced Atlassian Bamboo features are not compatible with GitLab. These features
include, but are not limited to, the ability to watch the build logs from the GitLab UI.
