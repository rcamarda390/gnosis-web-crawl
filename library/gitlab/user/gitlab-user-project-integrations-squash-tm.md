---
title: "Squash TM"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/squash_tm
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Squash TM."
relates_to:
---

# Squash TM

> Source: https://docs.gitlab.com/user/project/integrations/squash_tm · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Squash TM.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

When [Squash TM](https://www.squashtest.com/en/squash-gitlab-platform) (Test Management)
integration is enabled and configured in GitLab, issues (typically user stories) created in GitLab
are synchronized as requirements in Squash TM, and test progress is reported in GitLab issues.

<i class="fa-youtube-play" aria-hidden="true"></i>
For an overview of optimizing your DevSecOps workflow with the Squash TM and GitLab integration,
see [Leverage Requirements and Test management in your SDLC](https://www.youtube.com/watch?v=XAiNUmBiqm4).

## Configure Squash TM

1. Optional. Ask your system administrator to [configure a token in the properties file](https://tm-en.doc.squashtest.com/latest/redirect/gitlab-integration-token.html).
1. Follow the [Squash TM documentation](https://tm-en.doc.squashtest.com/latest/redirect/gitlab-integration-configuration.html) to:
   1. Create a GitLab server.
   1. Enable the Xsquash4GitLab plugin.
   1. Configure a synchronization.
   1. From the panel, copy the following fields to use later in GitLab:

      -.
      - if your Squash TM system administrator configured one at step 1.

## Configure GitLab

Prerequisites:

- The Squash TM webhook URL must be publicly accessible.
  On GitLab Self-Managed, an administrator can instead
  [allow requests to the local network](https://docs.gitlab.com/security/webhooks.md#allow-requests-to-the-local-network-from-webhooks-and-integrations).

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Select Squash TM.
1. Ensure that the toggle is enabled.
1. In the section, indicate which type of issue is concerned by the real-time synchronization.
1. Complete the fields:

   - Enter the.
   - Enter the if your Squash TM system administrator configured it earlier.
