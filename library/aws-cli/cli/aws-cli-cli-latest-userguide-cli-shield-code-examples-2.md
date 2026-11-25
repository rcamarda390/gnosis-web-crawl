---
title: "Shield examples using AWS CLI: delete-protection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_shield_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Shield examples using AWS CLI: delete-protection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-shield-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-shield-code-examples-3.md
---

# Shield examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_shield_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Shield examples using AWS CLI: delete-protection.

## delete-protection

<a name="shield_DeleteProtection_cli_topic"></a>

The following code example shows how to use delete-protection.

AWS CLI
To remove AWS Shield Advanced protection from an AWS resource
The following delete-protection example removes the specified AWS Shield Advanced protection.

```
aws shield delete-protection \
    --protection-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Removing AWS Shield Advanced from an AWS Resource](https://docs.aws.amazon.com/waf/latest/developerguide/remove-protection.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [DeleteProtection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/delete-protection.html) in *AWS CLI Command Reference*.

## describe-attack

<a name="shield_DescribeAttack_cli_topic"></a>

The following code example shows how to use describe-attack.

AWS CLI
To retrieve a detailed description of an attack
The following describe-attack example displays details about the DDoS attack with the specified attack ID. You can obtain attack IDs by running the list-attacks command.

```
aws shield describe-attack \
    --attack-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:
