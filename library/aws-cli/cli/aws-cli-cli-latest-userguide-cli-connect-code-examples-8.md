---
title: "Connect Customer examples using AWS CLI: update-user-security-profiles"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Connect Customer examples using AWS CLI: update-user-security-profiles."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-connect-code-examples-7.md
---

# Connect Customer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Customer examples using AWS CLI: update-user-security-profiles.

## update-user-security-profiles

<a name="connect_UpdateUserSecurityProfiles_cli_topic"></a>

The following code example shows how to use update-user-security-profiles.

AWS CLI
To update a user's security profiles
The following update-user-security-profiles example updates the security profile for the specified Amazon Connect user.

```
aws connect update-user-security-profiles \
    --security-profile-ids {{12345678-1234-1234-1234-1234567892111}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Assign Permissions: Security Profiles](https://docs.aws.amazon.com/connect/latest/adminguide/connect-security-profiles.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [UpdateUserSecurityProfiles](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/update-user-security-profiles.html) in *AWS CLI Command Reference*.
