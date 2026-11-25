---
title: "System notes"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/system_notes
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use System notes."
relates_to:
---

# System notes

> Source: https://docs.gitlab.com/user/project/system_notes · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use System notes.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

System notes are short descriptions that help you understand the history of events
that occur during the lifecycle of a GitLab object, such as:

- [Alerts](https://docs.gitlab.com/operations/incident_management/alerts.md).
- [Designs](https://docs.gitlab.com/user/project/issues/design_management.md).
- [Issues](https://docs.gitlab.com/user/project/issues/_index.md).
- [Merge requests](by-subject/gitlab/user/gitlab-user-project-merge-requests.md).
- [Objectives and key results](by-subject/gitlab/user/gitlab-user-okrs.md) (OKRs).
- [Tasks](https://docs.gitlab.com/user/tasks.md).

GitLab logs information about events triggered by Git or the GitLab application
in system notes. System notes use the format <Author> <action> <time ago>.

## Show or filter system notes

By default, system notes do not display. When displayed, they are shown oldest first.
If you change the filter or sort options, your selection is remembered across sections.
For all item types except merge requests, the filtering options are:

- Show all activity displays both comments and history.
- Show comments only hides system notes.
- Show history only hides user comments.

Merge requests provide more granular filtering options.

### On an epic

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Plan > Work items.
1. In the filter bar, select the filter Type, operator is, and value Epic.
1. Identify your desired epic, and select its title.
1. Go to the Activity section.
1. For Sort or filter, select Show all activity.

### On an issue

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Plan > Work items, then filter by Type = Issue and select your issue.
1. Go to Activity.
1. For Sort or filter, select Show all activity.

### On a merge request

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Merge requests and find your merge request.
1. Go to Activity.
1. For Sort or filter, select Show all activity to see all system notes.
   To narrow the types of system notes returned, select one or more of:

   - Approvals
   - Assignees &amp; Reviewers
   - Comments
   - Commits &amp; branches
   - Edits
   - Labels
   - Lock status
   - Mentions
   - Merge request status
   - Tracking

## Privacy considerations

You can see only the system notes linked to objects you can access.

For example, if someone mentions your issue 111 in an issue in their private project:

- The project members see the following note in issue 111: Alex Garcia mentioned in agarcia/private-project#222.
- Non-members of the project can't see the note at all.

## Related topics

- [Notes API](https://docs.gitlab.com/api/notes.md)
