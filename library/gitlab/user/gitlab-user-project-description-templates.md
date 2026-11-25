---
title: "Description templates"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/description_templates
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Description templates."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-description-templates-2.md
---

# Description templates

> Source: https://docs.gitlab.com/user/project/description_templates · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Description templates.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Work item support](https://gitlab.com/gitlab-org/gitlab/-/issues/512208) introduced in GitLab 17.10.
- Support for epics [introduced](https://gitlab.com/groups/gitlab-org/-/epics/16088) in GitLab 17.10 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named work_item_epics. Enabled by default. Introduced in [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta).
- Support for epics [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/468310) in GitLab 18.1. Feature flag work_item_epics removed.

Description templates standardize and automate how issues and merge requests are created in GitLab.

Description templates:

- Create consistent layouts for issues and merge requests across projects.
- Provide specialized templates for different workflow stages and purposes.
- Support custom templates for projects, groups, and the entire instance.
- Auto-populate fields with variables and quick actions.
- Ensure proper tracking of bugs, features, and other work items.
- Format [Service Desk email responses](https://docs.gitlab.com/user/project/service_desk/configure.md#use-a-custom-template-for-service-desk-tickets).

You can define templates to use as descriptions
for your:

- [Issues](https://docs.gitlab.com/user/project/issues/_index.md)
- [Epics](https://docs.gitlab.com/user/group/epics/_index.md) (requires group-level description templates)
- [Tasks](https://docs.gitlab.com/user/tasks.md)
- [Objectives and key results](by-subject/gitlab/user/gitlab-user-okrs.md)
- [Incidents](https://docs.gitlab.com/operations/incident_management/manage_incidents.md)
- [Service Desk tickets](https://docs.gitlab.com/user/project/service_desk/_index.md)
- [Merge requests](by-subject/gitlab/user/gitlab-user-project-merge-requests.md)

Projects inherit templates from their group and instance.

Templates must be:

- Saved with the .md extension.
- Stored in your project's repository in the .gitlab/issue_templates or .gitlab/merge_request_templates directory.
- Present on the default branch.

## Create a description template

Create a new description template as a Markdown (.md) file inside the .gitlab/issue_templates/ directory in your repository.

To create a work item description template:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Repository.
1. Next to the default branch, select.
1. Select New file.
1. Next to the default branch, in the File name text box, enter .gitlab/issue_templates/mytemplate.md,
   where mytemplate is the name of your template.
1. Commit to your default branch.

To check if this has worked correctly:

1. [Create a new issue](https://docs.gitlab.com/user/project/issues/create_issues.md) or
   [create a new epic](https://docs.gitlab.com/user/group/epics/manage_epics.md#create-an-epic).
1. See if you can find your description template in the Choose a template dropdown list.

## Create a merge request template

Similarly to issue templates, create a new Markdown (.md) file inside the
.gitlab/merge_request_templates/ directory in your repository.
Unlike issue templates, merge requests have additional inheritance rules that depend on the contents
of commit messages and branch names.
For more information, see [creating merge requests](https://docs.gitlab.com/user/project/merge_requests/creating_merge_requests.md).

To create a merge request description template for a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Repository.
1. Next to the default branch, select.
1. Select New file.
1. Next to the default branch, in the File name text box, enter .gitlab/merge_request_templates/mytemplate.md,
   where mytemplate is the name of your merge request template.
1. Commit to your default branch.

To check if this has worked correctly, [create a new merge request](https://docs.gitlab.com/user/project/merge_requests/creating_merge_requests.md)
and see if you can find your description template in the Choose a template dropdown list.
