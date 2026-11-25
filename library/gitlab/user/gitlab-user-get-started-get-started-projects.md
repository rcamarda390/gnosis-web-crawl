---
title: "Get started organizing work with projects"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/get_started/get_started_projects
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Get started organizing work with projects."
relates_to:
  - by-subject/gitlab/user/gitlab-user-get-started-get-started-projects-2.md
---

# Get started organizing work with projects

> Source: https://docs.gitlab.com/user/get_started/get_started_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Get started organizing work with projects.

Projects in GitLab organize all the data for a specific development project.
A project is where you work with your team, store your files, and manage your tasks.

Use projects to:

- Write and save code
- Track issues and tasks
- Collaborate on code changes
- Test and deploy your app

Project creation and maintenance is part of a larger workflow:

Organize work with projects is part of the plan stage in a development workflow.

## Step 1: Create a project

Start by creating a new project in GitLab to contain your codebase,
documentation, and related resources.

A project contains a repository. A repository contains all the files,
directories, and data related to your work.

When you create the project, review and configure the following settings to align with your development workflow and collaboration requirements:

- Visibility level
- Merge request approvals
- Issue tracking
- CI/CD pipelines
- Description templates for entities like issues or merge requests

For more information, see:

- [Create a project](by-subject/gitlab/user/gitlab-user-project.md)
- [Manage projects](by-subject/gitlab/user/gitlab-user-project-working-with-projects.md)
- [Project visibility](by-subject/gitlab/user/gitlab-user-public-access.md)
- [Project settings](by-subject/gitlab/user/gitlab-user-project-settings.md)
- [Description templates](by-subject/gitlab/user/gitlab-user-project-description-templates.md)

## Step 2: Secure and control access to projects

Use the following tools to manage secure access to your projects:

- Project access tokens: Grant specific access rights to automated tools or external systems for secure integration.
- Deploy keys: Grant read-only access to your repositories to securely deploy your project to external systems.
- Deploy tokens: Grant temporary, limited access to your project's repository and registry for secure deployments and automation.

For more information, see:

- [Project access tokens](https://docs.gitlab.com/user/project/settings/project_access_tokens.md)
- [Deploy keys](by-subject/gitlab/user/gitlab-user-project-deploy-keys.md)
- [Deploy tokens](by-subject/gitlab/user/gitlab-user-project-deploy-tokens.md)

## Step 3: Collaborate and share projects

You can invite multiple projects to a group, sometimes called
sharing a project with a group. Each project has its own repository,
issues, merge requests, and other features.

With multiple projects in a group, team members can collaborate on individual
projects while having a high-level view of all the work done in the group.

To further refine access to your projects, you can add subgroups to
your group.

For more information, see:

- [Share projects](by-subject/gitlab/user/gitlab-user-project-members-sharing-projects-groups.md)
- [Subgroups](https://docs.gitlab.com/user/group/subgroups/_index.md)

## Step 4: Enhance project discoverability and recognition

Use the search box to quickly find specific projects,
issues, merge requests, or code snippets across your GitLab instance.

To make projects easier to find:

- Create a consistent and recognizable naming scheme for your projects with reserved project and group names.
- Add badges to your project's README file. Badges can display important information,
  like build status, project health, test coverage, or version number.
- Assign project topics. Topics are labels that help you organize and find projects.

For more information, see:

- [Reserved project and group names](by-subject/gitlab/user/gitlab-user-reserved-names.md)
- [Search](by-subject/gitlab/user/gitlab-user-search.md)
- [Badges](by-subject/gitlab/user/gitlab-user-project-badges.md)
- [Project topics](by-subject/gitlab/user/gitlab-user-project-project-topics.md)

## Step 5: Boost development efficiency and maintain code quality

Use code intelligence features to enhance your productivity and
maintain a high-quality codebase, such as:

- Code navigation
- Hover information
- Auto-completion

Code intelligence is a range of tools
that help you efficiently explore, analyze, and maintain your codebase.

To quickly locate and go to specific files in your project,
use the file finder.

For more information, see:

- [Code intelligence](by-subject/gitlab/user/gitlab-user-project-code-intelligence.md)
- [Files](https://docs.gitlab.com/user/project/repository/files/_index.md)
