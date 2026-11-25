---
title: "Get started managing code"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/get_started/get_started_managing_code
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Get started managing code."
relates_to:
  - by-subject/gitlab/user/gitlab-user-get-started-get-started-managing-code-2.md
---

# Get started managing code

> Source: https://docs.gitlab.com/user/get_started/get_started_managing_code · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Get started managing code.

GitLab provides tools for the full software development lifecycle,
from code creation to delivery.

Learn more about creating and managing code in GitLab.
The process includes authoring your code, having it reviewed,
committing it with version control, and updating it over time.

This process is part of a larger workflow:

Manage your code in the Create stage of the GitLab DevOps lifecycle.

## Step 1: Create a repository

A project is a centralized location where you collaborate with others, track issues,
manage merge requests, and automate CI/CD pipelines, among many other things.

Each project contains a repository, where you can store your code, documentation,
and other files related to your software development work.
Changes made to files in the repository are tracked, so you can view a history.

While a repository focuses on version control for source code,
a project provides a comprehensive environment for the entire development lifecycle.

For more information, see [create a repository](by-subject/gitlab/user/gitlab-user-project-repository.md).

## Step 2: Write your code

You have many options for how and where you write your code.

You can use the GitLab UI and develop right in your browser.
You have two options:

- The plain text editor, called the Web Editor, which you can use to edit a single file.
- A more full-featured editor, called the Web IDE, which you can use to edit multiple files.

Prefer to work locally? Use Git to clone the repository to your computer,
and develop in the IDE of your choice.
Then you can use one of the GitLab editor extensions to assist in interacting with GitLab.

Don't want to use either of the first two options?
Launch a remote development environment, and work from the cloud.

You can further split your development environment by creating separate workspaces.
Workspaces are separate development environments you use to ensure different projects
don't interfere with one another.

For more information, see:

- [Create a file in the repository from the UI](by-subject/gitlab/user/gitlab-user-project-repository.md)
- [Open a file in the Web IDE](https://docs.gitlab.com/user/project/web_ide/_index.md#from-a-file)
- [Create a remote development environment with workspaces](https://docs.gitlab.com/user/workspace/_index.md)
- [Available editor extensions](https://docs.gitlab.com/editor_extensions/_index.md)

For other help writing code, use Code Suggestions.

## Step 3: Save changes and push to GitLab

When your changes are ready, you should commit them to GitLab,
where you can share them with others on your team.

To commit your changes, first copy them:

- From your local computer, in your own branch
- To GitLab, on a remote computer, to the default branch.

To copy files between branches, you create a merge request.
How you do this depends on where you authored the code and the tools you use to create it.
But the idea is to create a merge request that takes the contents of your source branch
and proposes combining them into the target branch.

For more information, see:

- [Use Git to create a merge request](https://docs.gitlab.com/tutorials/make_first_git_commit/_index.md)
- [Use the UI to create a merge request when you add, edit, or upload a file](https://docs.gitlab.com/user/project/merge_requests/creating_merge_requests.md)
