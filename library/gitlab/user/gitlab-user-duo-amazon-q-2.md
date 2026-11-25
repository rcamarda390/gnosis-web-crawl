---
title: "GitLab Duo with Amazon Q: Use GitLab Duo with Amazon Q in a merge request"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_amazon_q
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12"
task: "Use GitLab Duo with Amazon Q: Use GitLab Duo with Amazon Q in a merge request."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-amazon-q.md
  - by-subject/gitlab/user/gitlab-user-duo-amazon-q-3.md
---

# GitLab Duo with Amazon Q

> Source: https://docs.gitlab.com/user/duo_amazon_q · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo with Amazon Q: Use GitLab Duo with Amazon Q in a merge request.

## Use GitLab Duo with Amazon Q in a merge request

To invoke GitLab Duo with Amazon Q for a merge request, you will use [quick actions](by-subject/gitlab/user/gitlab-user-project-quick-actions.md).

### Review a merge request

Amazon Q can analyze your merge request and suggest improvements to your code.
It can find things like security issues, quality issues, inefficiencies,
and other errors.

[You can have Amazon Q review automatically](https://docs.gitlab.com/user/setup.md#enter-the-arn-in-gitlab-and-enable-amazon-q)
when you open or reopen a merge request, or you can manually start a review.

To manually start:

1. Open your merge request.
1. On the Overview tab, in a comment, type /q review.
1. Select Comment.

Amazon Q performs a review of the merge request changes
and displays the results in comments.

### Make code changes based on feedback

Amazon Q can make code changes based on reviewer feedback.

1. Open a merge request that has reviewer feedback.
1. On the Overview tab, go to the comment you want to address.
1. Below the comment, in the Reply box, type /q dev.
1. Select Add comment now.

Amazon Q proposes changes to the merge request based on the reviewer's comments and feedback.

### Generate unit tests

Generate new unit tests for your code using Amazon Q.

#### From an issue

1. Create an issue.
1. Use one of the following options to request that tests be generated for your code:
   - In the issue description, describe your request and select Save changes.
   - In a comment, type /q dev and select Comment.

Amazon Q creates a merge request with the suggested tests.

#### From a merge request

1. Open your merge request.
1. On the Changes tab, leave an inline comment where you want to add tests. Include
   as much detail as possible in your feedback, such as file name, class name, and line number.
1. In the comment, type /q dev on a new line and select Add comment now.

Amazon Q updates the merge request with the suggested tests.

## Authentication and authorization

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/506641) in GitLab 17.9.

GitLab Duo with Amazon Q uses a composite identity to authenticate requests.

> [!note]
> Support for a composite identity in other areas of the product
> is proposed in [issue 511373](https://gitlab.com/gitlab-org/gitlab/-/issues/511373).

The token that authenticates requests is a composite of two identities:

- The primary author, which is the Amazon Q [service account](https://docs.gitlab.com/profile/service_accounts.md).
  This service account is instance-wide and has the Developer role
  on the project where the Amazon Q quick action was used. The service account is the owner of the token.
- The secondary author, which is the human user who submitted the quick action.
  This user's id is included in the scopes of the token.

This composite identity ensures that any activities authored by Amazon Q are
correctly attributed to the Amazon Q service account.
At the same time, the composite identity ensures that there is no
[privilege escalation](https://en.wikipedia.org/wiki/Privilege_escalation) for the human user.

This [dynamic scope](https://github.com/doorkeeper-gem/doorkeeper/pull/1739)
is checked during the authorization of the API request.
When authorization is requested, GitLab validates that both the service account
and the user who originated the quick action have sufficient permissions.

```mermaid
flowchart TD
    accTitle: Authentication flow for GitLab Duo
    accDescr: API requests are checked against user permissions first, then service account permissions, with access denied if either check fails.

    A[API Request] --> B{Human user has access?}
    B -->|No| D[Access denied]
    B -->|Yes| C{Service account has access?}
    C -->|No| D
    C -->|Yes| E[API request succeeds]
```
