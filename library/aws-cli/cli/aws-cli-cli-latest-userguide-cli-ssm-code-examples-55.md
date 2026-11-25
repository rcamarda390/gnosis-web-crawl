---
title: "Systems Manager examples using AWS CLI: label-parameter-version"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: label-parameter-version."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-54.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-56.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: label-parameter-version.

## label-parameter-version

<a name="ssm_LabelParameterVersion_cli_topic"></a>

The following code example shows how to use label-parameter-version.

AWS CLI
Example 1: To add a label to latest version of a parameter
The following label-parameter-version example adds a label to the latest version of the specified parameter.

```
aws ssm label-parameter-version \
    --name {{"MyStringParameter"}} \
    --labels {{"ProductionReady"}}
```
Output:

```
{
    "InvalidLabels": [],
    "ParameterVersion": 3
}
```
For more information, see [Working with parameter labels](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-labels.html) in the *AWS Systems Manager User Guide*.
Example 2: To add a label to a specific version of a parameter
The following label-parameter-version example adds a label to the specified version of a parameter.

```
aws ssm label-parameter-version \
    --name {{"MyStringParameter"}} \
    --labels {{"ProductionReady"}} \
    --parameter-version {{"2"}} \
    --labels {{"DevelopmentReady"}}
```
Output:

```
{
    "InvalidLabels": [],
    "ParameterVersion": 2
}
```
For more information, see [Working with parameter labels](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-labels.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [LabelParameterVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/label-parameter-version.html) in *AWS CLI Command Reference*.

## list-association-versions

<a name="ssm_ListAssociationVersions_cli_topic"></a>

The following code example shows how to use list-association-versions.

AWS CLI
To list all versions of an association for a specific association ID
The following list-association-versions example lists all versions of the specified associations.

```
aws ssm list-association-versions \
    --association-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
"AssociationVersions": [
        {
            "AssociationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "AssociationVersion": "1",
            "CreatedDate": 1550505536.726,
            "Name": "AWS-UpdateSSMAgent",
            "Parameters": {
                "allowDowngrade": [
                    "false"
                ],
                "version": [
                    ""
                ]
            },
            "Targets": [
                {
                    "Key": "InstanceIds",
                    "Values": [
                        "i-1234567890abcdef0"
                    ]
                }
            ],
            "ScheduleExpression": "cron(0 00 12 ? * SUN *)",
            "AssociationName": "UpdateSSMAgent"
        }
    ]
}
```
For more information, see [Working with associations in Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/state-manager-associations.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [ListAssociationVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/list-association-versions.html) in *AWS CLI Command Reference*.
