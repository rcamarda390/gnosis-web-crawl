---
title: "Systems Manager examples using AWS CLI: send-command (cont. 7)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: send-command (cont. 7)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-77.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-79.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: send-command (cont. 7).

## send-command (cont. 7)

```
aws ssm send-command \
    --document-name {{"AWS-RunPowerShellScript"}} \
    --parameters commands=["echo helloWorld"] \
    --targets {{Key=tag:Env,Values=Dev,Test}}
```
Output:

```
{
    "Command": {
        "CommandId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
        "DocumentName": "AWS-RunPowerShellScript",
        "DocumentVersion": "",
        "Comment": "",
        "ExpiresAfter": 1550181014.717,
        "Parameters": {
            "commands": [
                "echo helloWorld"
            ]
        },
        "InstanceIds": [],
        "Targets": [
            {
                "Key": "tag:Env",
                "Values": [
                    "Dev",
                    "Test"
                ]
            }
        ],
        "RequestedDateTime": 1550173814.717,
        "Status": "Pending",
        "StatusDetails": "Pending",
        "OutputS3BucketName": "",
        "OutputS3KeyPrefix": "",
        "MaxConcurrency": "50",
        "MaxErrors": "0",
        "TargetCount": 0,
        "CompletedCount": 0,
        "ErrorCount": 0,
        "DeliveryTimedOutCount": 0,
        "ServiceRole": "",
        "NotificationConfig": {
            "NotificationArn": "",
            "NotificationEvents": [],
            "NotificationType": ""
        },
        "CloudWatchOutputConfig": {
            "CloudWatchLogGroupName": "",
            "CloudWatchOutputEnabled": false
        }
    }
}
```
For more information, see [Running Commands Using Systems Manager Run Command](https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html) in the *AWS Systems Manager User Guide*.
Example 8: To run a command that uses a shared document
The following send-command example runs a shared document on a target instance.

```
aws ssm send-command \
    --document-name {{"arn:aws:ssm:us-west-2:123456789012:document/ExampleDocument"}} \
    --targets {{"Key=instanceids,Values=i-1234567890abcdef0"}}
```
Output:

## send-command (cont. 8)

```
{
    "Command": {
        "CommandId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE88888",
        "DocumentName": "arn:aws:ssm:us-west-2:123456789012:document/ExampleDocument",
        "DocumentVersion": "",
        "Comment": "",
        "ExpiresAfter": 1550181014.717,
        "Parameters": {},
        "InstanceIds": [],
        "Targets": [
            {
                "Key": "instanceids",
                "Values": [
                    "i-1234567890abcdef0"
                ]
            }
        ],
        "RequestedDateTime": 1550173814.717,
        "Status": "Pending",
        "StatusDetails": "Pending",
        "OutputS3BucketName": "",
        "OutputS3KeyPrefix": "",
        "MaxConcurrency": "50",
        "MaxErrors": "0",
        "TargetCount": 0,
        "CompletedCount": 0,
        "ErrorCount": 0,
        "DeliveryTimedOutCount": 0,
        "ServiceRole": "",
        "NotificationConfig": {
            "NotificationArn": "",
            "NotificationEvents": [],
            "NotificationType": ""
        },
        "CloudWatchOutputConfig": {
            "CloudWatchLogGroupName": "",
            "CloudWatchOutputEnabled": false
        }
    }
}
```
For more information, see [Using shared SSM documents](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-using-shared.html) in the *AWS Systems Manager User Guide*.
+  For API details, see [SendCommand](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ssm/send-command.html) in *AWS CLI Command Reference*.
