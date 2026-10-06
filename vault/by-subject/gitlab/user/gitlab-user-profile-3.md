---
title: "User account: Add external accounts to your user profile page"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/profile
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use User account: Add external accounts to your user profile page."
relates_to: ["gitlab-user-profile", "gitlab-user-profile-2", "gitlab-user-profile-4"]
---

# User account

> Source: https://docs.gitlab.com/user/profile · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use User account: Add external accounts to your user profile page.

## Add external accounts to your user profile page

You can add links to certain other external accounts you might have, like Discord and X (formerly Twitter).
They can help other users connect with you on other platforms.

To add links to other accounts:

1. In the upper-right corner, select your avatar.
1. Select **Edit profile**.
1. In the **Main settings** section, add your:
   - Discord [user ID](https://support.discord.com/hc/en-us/articles/206346498-Where-can-I-find-my-User-Server-Message-ID).
   - BlueSky [`did:plc` identifier](https://atproto.com/specs/did). To find your identifier, [resolve your user handle](https://bsky.social/xrpc/com.atproto.identity.resolveHandle?handle=USER_HANDLE).
   - Discord [user ID](https://support.discord.com/hc/en-us/articles/206346498-Where-can-I-find-my-User-Server-Message-ID).
   - GitHub username.
   - LinkedIn profile name.
   - [Mastodon handle](#add-a-mastodon-handle).
   - [ORCID](https://orcid.org/).
   - X (formerly Twitter) @username.

   Your user ID or username must be 500 characters or less.
1. Select **Update profile settings**.

## Add a Mastodon handle

{{< history >}}

- Ability to verify Mastodon account using your GitLab user profile [added](https://gitlab.com/gitlab-org/gitlab/-/issues/433391) in GitLab 17.4 [with a feature flag](../../administration/feature_flags/list.md) named `verify_mastodon_user`. Disabled by default.
- Ability to verify Mastodon account using your GitLab user profile [generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/504194) in GitLab 18.8. Feature flag `verify_mastodon_user` removed.

{{< /history >}}

To add a Mastodon handle:

1. Add Mastodon handle to your GitLab profile.
   1. Sign in to GitLab.
   1. In the upper-right corner, select your avatar.
   1. Select **Edit profile**.
   1. In the **Social accounts** section, go to **Mastodon** and enter your handle. For example: `@alex.garcia@exampleServer`.
   1. Select **Update profile settings**.
1. Get the verification URI.
   1. In the upper-right corner, select your avatar.
   1. Select your name or username.
   1. On the right side, select your Mastodon handle.
   1. Copy the URI from the page that opens.
1. Add verification to Mastodon.
   1. Go to your Mastodon profile settings.
   1. In the **Extra fields** section, enter the URI from earlier.
   1. Save your Mastodon profile changes.

Verify that a green checkmark is displayed next to your GitLab site's extra field in Mastodon.
If a green checkmark is not displayed, you may need to perform additional troubleshooting.

## Show private contributions on your user profile page

In the user contribution calendar graph and recent activity list, you can see your [contribution actions](contributions_calendar.md#user-contribution-events) to private projects.

To show private contributions:

1. In the upper-right corner, select your avatar.
1. Select **Edit profile**.
1. In the **Main settings** section, select the **Include private contributions on my profile** checkbox.
1. Select **Update profile settings**.

## Add your gender pronouns

You can add your gender pronouns to your GitLab account to be displayed next to
your name in your profile.

To specify your pronouns:

1. In the upper-right corner, select your avatar.
1. Select **Edit profile**.
1. In the **Pronouns** text box, enter your pronouns. The text must be 50 characters or less.
1. Select **Update profile settings**.

## Add your name pronunciation

You can add your name pronunciation to your GitLab account. This is displayed in your profile, below
your name.

To add your name pronunciation:

1. In the upper-right corner, select your avatar.
1. Select **Edit profile**.
1. In the **Pronunciation** text box, enter how your name is pronounced. The pronunciation must be plain text and 255 characters or less.
1. Select **Update profile settings**.
