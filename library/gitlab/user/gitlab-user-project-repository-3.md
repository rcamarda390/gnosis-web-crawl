---
title: "Repository: Related topics"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/repository
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Repository: Related topics."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-repository.md
  - by-subject/gitlab/user/gitlab-user-project-repository-2.md
---

# Repository

> Source: https://docs.gitlab.com/user/project/repository · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Repository: Related topics.

## Related topics

- [GitLab for VS Code extension](https://docs.gitlab.com/editor_extensions/visual_studio_code/_index.md)
- [Lock files and prevent change conflicts](https://docs.gitlab.com/user/file_lock.md)
- [Repository API](https://docs.gitlab.com/api/repositories.md)
- [Files](https://docs.gitlab.com/user/project/files/_index.md)
- [Branches](https://docs.gitlab.com/user/project/branches/_index.md)
- [Create a directory](https://docs.gitlab.com/user/project/web_editor.md#create-a-directory)
- [Find file history](https://docs.gitlab.com/user/project/files/git_history.md)
- [Identify changes by line (Git blame)](https://docs.gitlab.com/user/project/files/git_blame.md)

## Search sequence of pushes to a repository

If it seems that a commit has gone "missing", search the sequence of pushes to a repository.
This [Stack Overflow thread](https://stackoverflow.com/questions/13468027/the-mystery-of-the-missing-commit-across-merges)
describes how you can end up in this state without a force push. Another cause can be a misconfigured
[server hook](https://docs.gitlab.com/administration/server_hooks.md) that changes a HEAD ref in a git reset operation.

If you look at the output from the sample code below for the target branch, you
see a discontinuity in the from/to commits as you step through the output.
The commit_from of each new push should equal the commit_to of the previous push.
A break in that sequence indicates one or more commits have been "lost" from the repository history.

Using the [rails console](https://docs.gitlab.com/administration/operations/rails_console.md#starting-a-rails-console-session),
the following example checks the last 100 pushes and prints the commit_from and commit_to entries:

```ruby
p = Project.find_by_full_path('project/path')
p.events.pushed_action.last(100).each do |e|
  printf "%-20.20s %8s...%8s (%s)", e.push_event_payload[:ref], e.push_event_payload[:commit_from], e.push_event_payload[:commit_to], e.author.try(:username)
end ; nil
```

Example output showing break in sequence at line 4:

```plaintext
master f21b07713251e04575908149bdc8ac1f105aabc3...6bc56c1f46244792222f6c85b11606933af171de root
master 6bc56c1f46244792222f6c85b11606933af171de...132da6064f5d3453d445fd7cb452b148705bdc1b root
master 132da6064f5d3453d445fd7cb452b148705bdc1b...a62e1e693150a2e46ace0ce696cd4a52856dfa65 root
master 58b07b719a4b0039fec810efa52f479ba1b84756...f05321a5b5728bd8a89b7bf530aa44043c951dce root
master f05321a5b5728bd8a89b7bf530aa44043c951dce...7d02e575fd790e76a3284ee435368279a5eb3773 root
```

## Error: Xcode fails to clone repository

GitLab provides an option to [restrict a list of allowed SSH keys](https://docs.gitlab.com/security/ssh_keys_restrictions.md).
If your SSH key is not on the allowed list, you might encounter an error like
The repository rejected the provided credentials.

To resolve this issue, create a new SSH key pair that meets the guidelines for
[supported SSH key types](https://docs.gitlab.com/ssh.md#supported-ssh-key-types). After you generate a
supported SSH key, try cloning the repository again.
