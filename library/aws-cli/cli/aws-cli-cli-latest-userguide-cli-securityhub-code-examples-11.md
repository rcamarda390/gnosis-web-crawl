---
title: "Security Hub CSPM examples using AWS CLI: create-insight"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: create-insight."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-12.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: create-insight.

## create-insight

<a name="securityhub_CreateInsight_cli_topic"></a>

The following code example shows how to use create-insight.

AWS CLI
To create a custom insight
The following create-insight example creates a custom insight named Critical role findings that returns critical findings that are related to AWS roles.

```
aws securityhub create-insight \
    --filters '{{{"ResourceType": [{ "Comparison": "EQUALS", "Value": "AwsIamRole"}], "SeverityLabel": [{"Comparison": "EQUALS", "Value": "CRITICAL"}]}}}' \
    --group-by-attribute {{"ResourceId"}} \
    --name {{"Critical role findings"}}
```
Output:

```
{
    "InsightArn": "arn:aws:securityhub:us-west-2:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Managing custom insights](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-custom-insights.html) in the *AWS Security Hub User Guide*.
+  For API details, see [CreateInsight](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/create-insight.html) in *AWS CLI Command Reference*.

## create-members

<a name="securityhub_CreateMembers_cli_topic"></a>

The following code example shows how to use create-members.

AWS CLI
To add accounts as member accounts
The following create-members example adds two accounts as member accounts to the requesting administrator account.

```
aws securityhub create-members \
    --account-details '{{[{"AccountId": "123456789111"}, {"AccountId": "123456789222"}]}}'
```
Output:

```
{
    "UnprocessedAccounts": []
}
```
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [CreateMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/create-members.html) in *AWS CLI Command Reference*.

## decline-invitations

<a name="securityhub_DeclineInvitations_cli_topic"></a>

The following code example shows how to use decline-invitations.

AWS CLI
To decline an invitation to be a member account
The following decline-invitations example declines an invitation to be a member account of the specified administrator account. The member account is the requesting account.

```
aws securityhub decline-invitations \
    --account-ids {{"123456789012"}}
```
Output:

```
{
    "UnprocessedAccounts": []
}
```
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [DeclineInvitations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/decline-invitations.html) in *AWS CLI Command Reference*.

## delete-action-target

<a name="securityhub_DeleteActionTarget_cli_topic"></a>

The following code example shows how to use delete-action-target.

AWS CLI
To delete a custom action
The following delete-action-target example deletes the custom action identified by the specified ARN.

```
aws securityhub delete-action-target \
    --action-target-arn {{"arn:aws:securityhub:us-west-2:123456789012:action/custom/Remediation"}}
```
Output:

```
{
    "ActionTargetArn": "arn:aws:securityhub:us-west-2:123456789012:action/custom/Remediation"
}
```
For more information, see [Creating a custom action and associating it with a CloudWatch Events rule](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-cwe-configure.html) in the *AWS Security Hub User Guide*.
+  For API details, see [DeleteActionTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/delete-action-target.html) in *AWS CLI Command Reference*.
