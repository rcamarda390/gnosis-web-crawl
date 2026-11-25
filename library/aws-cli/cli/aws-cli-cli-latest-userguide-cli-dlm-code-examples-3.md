---
title: "Amazon Data Lifecycle Manager examples using AWS CLI: update-lifecycle-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dlm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Data Lifecycle Manager examples using AWS CLI: update-lifecycle-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dlm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dlm-code-examples-2.md
---

# Amazon Data Lifecycle Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dlm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Data Lifecycle Manager examples using AWS CLI: update-lifecycle-policy.

## update-lifecycle-policy

<a name="dlm_UpdateLifecyclePolicy_cli_topic"></a>

The following code example shows how to use update-lifecycle-policy.

AWS CLI
Example 1: To enable a lifecycle policy
The following update-lifecycle-policy example enables the specified lifecycle policy.

```
aws dlm update-lifecycle-policy \
    --policy-id {{policy-0123456789abcdef0}} \
    --state {{ENABLED}}
```
This command produces no output.
For more information, see [Modify Amazon Data Lifecycle Manager policies](https://docs.aws.amazon.com/ebs/latest/userguide/modify.html) in the *Amazon EBS User Guide*.
Example 2: To disable a lifecycle policy
The following update-lifecycle-policy example disables the specified lifecycle policy.

```
aws dlm update-lifecycle-policy \
    --policy-id {{policy-0123456789abcdef0}} \
    --state {{DISABLED}}
```
This command produces no output.
For more information, see [Modify Amazon Data Lifecycle Manager policies](https://docs.aws.amazon.com/ebs/latest/userguide/modify.html) in the *Amazon EBS User Guide*.
Example 3: To update the details for lifecycle policy
The following update-lifecycle-policy example updates the target tags for the specified lifecycle policy.

```
aws dlm update-lifecycle-policy \
    --policy-id {{policy-0123456789abcdef0}} \
    --policy-details {{file://policyDetails.json}}
```
This command produces no output.
Other details not referenced in the file are not changed by the command.
Contents of policyDetails.json:

```
{
    "TargetTags": [
        {
            "Key": "costCenter",
            "Value": "120"
        },
        {
            "Key": "project",
            "Value": "lima"
        }
    ]
}
```
For more information, see [Modify Amazon Data Lifecycle Manager policies](https://docs.aws.amazon.com/ebs/latest/userguide/modify.html) in the *Amazon EBS User Guide*.
+  For API details, see [UpdateLifecyclePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dlm/update-lifecycle-policy.html) in *AWS CLI Command Reference*.
