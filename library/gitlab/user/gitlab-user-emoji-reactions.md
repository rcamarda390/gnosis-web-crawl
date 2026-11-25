---
title: "Emoji reactions"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/emoji_reactions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Emoji reactions."
relates_to:
---

# Emoji reactions

> Source: https://docs.gitlab.com/user/emoji_reactions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Emoji reactions.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

When you're collaborating online, you get fewer opportunities for high-fives
and thumbs-ups. React with emoji on:

- [Issues](https://docs.gitlab.com/user/project/issues/_index.md).
- [Tasks](https://docs.gitlab.com/user/tasks.md).
- [Merge requests](by-subject/gitlab/user/gitlab-user-project-merge-requests.md) and [snippets](https://docs.gitlab.com/user/snippets.md).
- [Epics](https://docs.gitlab.com/user/group/epics/_index.md).
- [Objectives and key results](by-subject/gitlab/user/gitlab-user-okrs.md).
- [Wiki pages](by-subject/gitlab/user/gitlab-user-project-wiki.md).
- Anywhere else you can have a comment thread.

Emoji reaction picker with various categories, including search box.

Emoji reactions make it much easier to give and receive feedback without a long
comment thread.

"Thumbs up" and "thumbs down" emoji are used to calculate an issue or merge request's position when
[sorting by popularity](https://docs.gitlab.com/user/project/issues/sorting_issue_lists.md#sort-by-popularity).

For more information, see the [emoji reactions API](https://docs.gitlab.com/api/emoji_reactions.md).

## Emoji reactions for comments

Emoji reactions can also be applied to individual comments when you want to
celebrate an accomplishment or agree with an opinion.

To add an emoji reaction:

1. In the upper-right corner of the comment, select the smile .
1. Select an emoji from the emoji picker.

To remove an emoji reaction, select the emoji again.

## Custom emoji

Custom emoji show in the emoji picker everywhere you can react with emoji.

To add an emoji reaction to a comment or description:

1. Select Add reaction .
1. Select the GitLab logo or scroll down to the Custom section.
1. Select an emoji from the emoji picker.

Custom emoji section in the reaction picker.

To use them in a text box, type the filename between two colons.
For example, :thank-you:.

### Upload custom emoji to a group

Upload your custom emoji to a group to use them in all its subgroups and projects.

Prerequisites:

- You must at least have the developer role for the group.

To upload custom emoji:

1. On a description or a comment, select Add reaction .
1. At the bottom of the emoji picker, select Create new emoji.
1. Enter a name and URL for the custom emoji.
1. Select Save.

You can also upload custom emoji to a GitLab instance with the GraphQL API.
For more information, see [use custom emoji with GraphQL](https://docs.gitlab.com/api/graphql/custom_emoji.md).
