---
title: "Troubleshoot source control: Push is rejected because the remote has new commits"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Troubleshoot source control: Push is rejected because the remote has new commits."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting-3.md
---

# Troubleshoot source control

> Source: https://code.visualstudio.com/docs/sourcecontrol/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot source control: Push is rejected because the remote has new commits.

## Push is rejected because the remote has new commits

A rejection containing non-fast-forward or fetch first means the remote branch has commits that your local branch doesn't contain. Git rejects the push to avoid overwriting remote history.

1. [Fetch the remote commits](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) and [review incoming and outgoing history](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md). Confirm that you're working on the intended branch and remote.

1. Commit your local changes or [stash unfinished work](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) before integrating the incoming commits.

1. [Pull the remote commits](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md), using your team's merge or rebase workflow. If conflicts occur, [resolve them](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md) and [complete the operation](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md).

1. [Push again](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md). The push can succeed once your branch includes the remote history and you have permission to update it.

> [!CAUTION]
> Don't force push to bypass this rejection. A force push can overwrite commits that others depend on. If you intentionally rewrote shared history, agree on a recovery plan with your collaborators first.

If the error instead mentions permissions or branch protection, use the next section rather than pulling repeatedly.

## Permission denied, read-only repository, or protected branch

These errors have different causes. Check the Git Output window for the failing command and the full error. Run git remote -v in the repository folder to confirm that the fetch and push URLs point to the intended repository.

| Symptom | Diagnosis and action |
|---------|----------------------|
| Authentication failed or Permission denied (publickey) | Git couldn't authenticate. For HTTPS, check the account and credentials stored by your [credential helper](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md). For SSH, check your key and agent using the [SSH authentication guidance](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-faq.md). Retry after correcting the credentials. |
| The remote reports that you don't have permission to push | Your account might have read access but not write access, or Git might be using credentials for the wrong account. Update the stored credentials, request write access from a maintainer, or push a branch to a fork you own. |
| The remote rejects an update to a protected branch or reports a repository rule violation | Authentication succeeded, but the host's policy blocks the update. Push your work to an allowed feature branch and open a pull request, or follow the checks required by your repository. Changing credentials or force pushing doesn't bypass these rules. |
| A local path reports Permission denied or Read-only file system | Git can't write to the working folder or .git directory. Check filesystem permissions, ownership, and whether the drive is mounted read-only. Restore write access for your account before retrying. |

Retry the failed operation after correcting its cause. Successful authentication doesn't grant repository write access or override branch protection.

## Push, pull, or sync doesn't finish

A Git operation that doesn't finish often indicates that Git is waiting for authentication but the credential prompt isn't visible.

1. Open the Git Output window and check the most recent command for an authentication error.

1. Configure a [Git credential helper](https://docs.github.com/get-started/getting-started-with-git/caching-your-github-credentials-in-git) for your operating system.

1. Run the operation again and complete any sign-in prompt.

[Git Credential Manager](https://github.com/GitCredentialManager/git-credential-manager) is the recommended credential helper for Windows, macOS, and Linux. Git for Windows includes Git Credential Manager.
