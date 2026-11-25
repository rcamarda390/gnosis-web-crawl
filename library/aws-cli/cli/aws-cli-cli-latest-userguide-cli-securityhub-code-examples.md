---
title: "Security Hub CSPM examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-2.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Security Hub CSPM.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## accept-administrator-invitation

<a name="securityhub_AcceptAdministratorInvitation_cli_topic"></a>

The following code example shows how to use accept-administrator-invitation.

AWS CLI
To accept an invitation from an administrator account
The following accept-administrator-invitation example accepts the specified invitation from the specified administrator account.

```
aws securityhub accept-administrator-invitation \
    --administrator-id {{123456789012}} \
    --invitation-id {{7ab938c5d52d7904ad09f9e7c20cc4eb}}
```
This command produces no output.
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [AcceptAdministratorInvitation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/accept-administrator-invitation.html) in *AWS CLI Command Reference*.

## accept-invitation

<a name="securityhub_AcceptInvitation_cli_topic"></a>

The following code example shows how to use accept-invitation.

AWS CLI
To accept an invitation from an administrator account
The following accept-invitation example accepts the specified invitation from the specified administrator account.

```
aws securityhub accept-invitation \
    --master-id {{123456789012}} \
    --invitation-id {{7ab938c5d52d7904ad09f9e7c20cc4eb}}
```
This command produces no output.
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [AcceptInvitation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/accept-invitation.html) in *AWS CLI Command Reference*.

## batch-delete-automation-rules

<a name="securityhub_BatchDeleteAutomationRules_cli_topic"></a>

The following code example shows how to use batch-delete-automation-rules.

AWS CLI
To delete automation rules
The following batch-delete-automation-rules example deletes the specified automation rule. You can delete one or more rules with a single command. Only the Security Hub administrator account can run this command.

```
aws securityhub batch-delete-automation-rules \
    --automation-rules-arns '{{["arn:aws:securityhub:us-west-2:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"]}}'
```
Output:

```
{
    "ProcessedAutomationRules": [
        "arn:aws:securityhub:us-west-2:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    ],
    "UnprocessedAutomationRules": []
}
```
For more information, see [Deleting automation rules](https://docs.aws.amazon.com/securityhub/latest/userguide/delete-automation-rules.html) in the *AWS Security Hub User Guide*.
+  For API details, see [BatchDeleteAutomationRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/batch-delete-automation-rules.html) in *AWS CLI Command Reference*.
