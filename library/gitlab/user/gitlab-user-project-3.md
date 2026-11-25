---
title: "Create a project: Why SHA-256?"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Create a project: Why SHA-256?."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project.md
  - by-subject/gitlab/user/gitlab-user-project-2.md
---

# Create a project

> Source: https://docs.gitlab.com/user/project · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Create a project: Why SHA-256?.

## Why SHA-256?

By default, Git uses the SHA-1 hashing algorithm
to generate a 40-character
ID for objects such as commits, blobs, trees, and tags. The SHA-1 algorithm was proven to be insecure when
[Google was able to produce a hash collision](https://security.googleblog.com/2017/02/announcing-first-sha1-collision.html).
The Git project is not yet impacted by these
kinds of attacks because of the way Git stores objects.

In SHA-256 repositories, the algorithm generates a 64-character ID instead of a 40-character ID.
The Git project determined that the SHA-256 feature is safe to use when they
[removed the experimental label](https://github.com/git/git/blob/master/Documentation/RelNotes/2.42.0.txt#L41-L45).

Federal regulations, such as NIST and CISA [guidelines](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions),
which [FedRamp](https://www.fedramp.gov/) enforces, have set a due date in 2030 to stop using SHA-1 and
encourage agencies to move away from SHA-1 earlier, if possible.

## Related topics

- [Create a project with git push](https://docs.gitlab.com/topics/git/project.md)
- [Reserved project and group names](by-subject/gitlab/user/gitlab-user-reserved-names.md)
- [Rules for project and group names](by-subject/gitlab/user/gitlab-user-reserved-names.md)
- [Manage projects](by-subject/gitlab/user/gitlab-user-project-working-with-projects.md)
