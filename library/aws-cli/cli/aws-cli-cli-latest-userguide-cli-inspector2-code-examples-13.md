---
title: "Amazon Inspector examples using AWS CLI: list-delegated-admin-accounts"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Inspector examples using AWS CLI: list-delegated-admin-accounts."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-14.md
---

# Amazon Inspector examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Inspector examples using AWS CLI: list-delegated-admin-accounts.

## list-delegated-admin-accounts

<a name="inspector2_ListDelegatedAdminAccounts_cli_topic"></a>

The following code example shows how to use list-delegated-admin-accounts.

AWS CLI
To list information about the delegated administrator account of your organization
The following list-delegated-admin-accounts example lists information about the delegated administrator account of your organization.

```
aws inspector2 list-delegated-admin-accounts
```
Output:

```
{
    "delegatedAdminAccounts": [
        {
            "accountId": "123456789012",
            "status": "ENABLED"
        }
    ]
}
```
For more information, see [Designating a delegated administrator for Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/admin-member-relationship.html) in the *Amazon Inspector User Guide*.
+  For API details, see [ListDelegatedAdminAccounts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector2/list-delegated-admin-accounts.html) in *AWS CLI Command Reference*.

## list-event-subscriptions

<a name="inspector_ListEventSubscriptions_cli_topic"></a>

The following code example shows how to use list-event-subscriptions.

AWS CLI
To list event subscriptions
The following list-event-subscriptions example lists all the event subscriptions for the assessment template with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-7sbz2Kz0.

```
aws inspector list-event-subscriptions \
    --resource-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-7sbz2Kz0}}
```
Output:

```
{
    "subscriptions": [
        {
            "eventSubscriptions": [
                {
                    "event": "ASSESSMENT_RUN_COMPLETED",
                    "subscribedAt": 1459455440.867
                }
            ],
            "resourceArn": "arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-7sbz2Kz0",
            "topicArn": "arn:aws:sns:us-west-2:123456789012:exampletopic"
        }
    ]
}
```
+  For API details, see [ListEventSubscriptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/list-event-subscriptions.html) in *AWS CLI Command Reference*.

## list-filters

<a name="inspector2_ListFilters_cli_topic"></a>

The following code example shows how to use list-filters.

AWS CLI
To list filters associated with the account that you used to activated Amazon Inspector
The following list-filters examples lists filters associated with the account that you used to activated Amazon Inspector.

```
aws inspector2 list-filters
```
Output:
