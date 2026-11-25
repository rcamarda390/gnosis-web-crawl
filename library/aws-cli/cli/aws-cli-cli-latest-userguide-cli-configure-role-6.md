---
title: "Using an IAM role in the AWS CLI: Clearing cached credentials"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-role.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using an IAM role in the AWS CLI: Clearing cached credentials."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role-5.md
---

# Using an IAM role in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-role.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using an IAM role in the AWS CLI: Clearing cached credentials.

## Clearing cached credentials

<a name="cli-configure-role-cache"></a>

When you use a role, the AWS CLI caches the temporary credentials locally until they expire. The next time you try to use them, the AWS CLI attempts to renew them on your behalf.

If your role's temporary credentials are [revoked](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html), they are not renewed automatically, and attempts to use them fail. However, you can delete the cache to force the AWS CLI to retrieve new credentials.

Linux or macOS

```BASH
$ rm -r ~/.aws/cli/cache
```

Windows

```BASH
C:\> del /s /q %UserProfile%\.aws\cli\cache
```
