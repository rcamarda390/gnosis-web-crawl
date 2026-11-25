---
title: "Security Hub CSPM examples using AWS CLI: delete-members"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: delete-members."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-14.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: delete-members.

## delete-members

<a name="securityhub_DeleteMembers_cli_topic"></a>

The following code example shows how to use delete-members.

AWS CLI
To delete member accounts
The following delete-members example deletes the specified member accounts from the requesting administrator account.

```
aws securityhub delete-members \
    --account-ids {{"123456789111"}} {{"123456789222"}}
```
Output:

```
{
    "UnprocessedAccounts": []
}
```
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [DeleteMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/delete-members.html) in *AWS CLI Command Reference*.

## describe-action-targets

<a name="securityhub_DescribeActionTargets_cli_topic"></a>

The following code example shows how to use describe-action-targets.

AWS CLI
To retrieve details about custom actions
The following describe-action-targets example retrieves information about the custom action identified by the specified ARN.

```
aws securityhub describe-action-targets \
    --action-target-arns {{"arn:aws:securityhub:us-west-2:123456789012:action/custom/Remediation"}}
```
Output:

```
{
    "ActionTargets": [
        {
            "ActionTargetArn": "arn:aws:securityhub:us-west-2:123456789012:action/custom/Remediation",
            "Description": "Action to send the finding for remediation tracking",
            "Name": "Send to remediation"
        }
    ]
}
```
For more information, see [Creating a custom action and associating it with a CloudWatch Events rule](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-cwe-configure.html) in the *AWS Security Hub User Guide*.
+  For API details, see [DescribeActionTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/describe-action-targets.html) in *AWS CLI Command Reference*.

## describe-hub

<a name="securityhub_DescribeHub_cli_topic"></a>

The following code example shows how to use describe-hub.

AWS CLI
To get information about a hub resource
The following describe-hub example returns the subscription date and other configuration settings for the specified hub resource. The hub resource is identified by its ARN.

```
aws securityhub describe-hub \
    --hub-arn {{"arn:aws:securityhub:us-west-2:123456789012:hub/default"}}
```
Output:

```
{
    "HubArn": "arn:aws:securityhub:us-west-2:123456789012:hub/default",
    "SubscribedAt": "2019-11-19T23:15:10.046Z",
    "AutoEnableControls": true,
    "ControlFindingGenerator": "SECURITY_CONTROL"
}
```
For more information, see [AWS::SecurityHub::Hub](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-securityhub-hub.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [DescribeHub](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/describe-hub.html) in *AWS CLI Command Reference*.
