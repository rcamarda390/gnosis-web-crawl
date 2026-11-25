---
title: "Repository"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/repository
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Repository."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-repository-2.md
---

# Repository

> Source: https://docs.gitlab.com/user/project/repository · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Repository.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Your [repository](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository) is a component
of your GitLab project. You store your code in your repository, and track changes to it with version
control.

Each repository is part of a [GitLab project](by-subject/gitlab/general/gitlab-user.md), and cannot exist without a GitLab project.
Your project provides the configuration options for your repository.

## Create a repository

To create a repository:

- [Create a project](by-subject/gitlab/general/gitlab-user.md) or
- [Fork an existing project](https://docs.gitlab.com/user/project/forking_workflow.md).

## Add files to a repository

You can add files to a repository:

- When you [create a project](by-subject/gitlab/general/gitlab-user.md), or
- After you create a project, using the following options:
  - [Web editor](https://docs.gitlab.com/user/project/web_editor.md#upload-a-file).
  - User Interface (UI).
  - [Command line](https://docs.gitlab.com/topics/git/add_files.md).

### Add a file from the UI

To add or upload a file from the GitLab UI:

1. In the top bar, select Search or go to and find your project.
1. Go to the directory you want to upload the file to.
1. Next to the directory name, select the plus icon > Upload file.
1. Drop or upload your file.
1. Enter a commit message.
1. Optional. To create a merge request with your changes, in Target branch, enter a branch name
   that's not your repository's [default branch](https://docs.gitlab.com/user/project/branches/default.md).
1. Select Upload file.

## Commit changes to a repository

You can commit your changes to a branch in the repository. When you use the command line,
use [git commit](https://docs.gitlab.com/topics/git/commands.md#git-commit).

For information about how to use commits to improve communication and collaboration,
trigger or skip pipelines, and reverting changes, see [commits](https://docs.gitlab.com/user/merge_requests/commits.md).

## Clone a repository

You can clone a repository using the:

- Command line:
  - [Clone with SSH](https://docs.gitlab.com/topics/git/clone.md#clone-with-ssh):
      Use SSH if you have SSH keys configured and want to authenticate without entering credentials for each operation.
  - [Clone with HTTPS](https://docs.gitlab.com/topics/git/clone.md#clone-with-https):
      Use HTTPS if you prefer to authenticate with a personal access token or if your network blocks SSH connections.
- GitLab UI:
  - [Clone and open in Apple Xcode](https://docs.gitlab.com/topics/git/clone.md#clone-and-open-in-apple-xcode)
  - [Clone and open in Visual Studio Code](https://docs.gitlab.com/topics/git/clone.md#clone-and-open-in-visual-studio-code)
  - [Clone and open in IntelliJ IDEA](https://docs.gitlab.com/topics/git/clone.md#clone-and-open-in-intellij-idea)

## Download repository source code

To download a repository's source code as a compressed file:

1. In the top bar, select Search or go to and find your project.
1. Above the file list, select Code.
1. From the options, select the files you want to download:

   - Source code:

     Download the source code from the current branch you're viewing.
     Available extensions: zip, tar, tar.gz, and tar.bz2.

   - Directory:

     Download a specific directory. Visible only when you view a subdirectory.
     Available extensions: zip, tar, tar.gz, and tar.bz2.

   - Artifacts:

     Download the artifacts from the latest CI/CD job.

The checksums of generated archives can change even if the repository itself doesn't
change. For example, this occurs if Git or a third-party library that GitLab uses changes.

> [!note]
> Do not use an archive checksum to confirm that two downloads contain the same repository contents.
> Instead, verify contents with [signed commits and tags](https://docs.gitlab.com/user/project/signed_commits/_index.md).

## View repository by Git revision

To view all repository files and folders at a specific Git revision, such as a commit SHA,
branch name, or tag:

1. In the top bar, select Search or go to and find your project.
1. At the top, select to open the Select Git revision dropdown list.
1. Select or search for a Git revision.

You can also view and browse files at a specific Git revision from the [commits](https://docs.gitlab.com/user/project/commits/_index.md) page.
