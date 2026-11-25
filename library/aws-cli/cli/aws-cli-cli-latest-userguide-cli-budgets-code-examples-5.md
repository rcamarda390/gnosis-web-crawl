---
title: "AWS Budgets examples using AWS CLI: update-notification"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_budgets_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Budgets examples using AWS CLI: update-notification."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-budgets-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-budgets-code-examples-4.md
---

# AWS Budgets examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_budgets_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Budgets examples using AWS CLI: update-notification.

## update-notification

<a name="budgets_UpdateNotification_cli_topic"></a>

The following code example shows how to use update-notification.

AWS CLI
To replace a notification for a Cost and Usage budget
The following update-notification example replaces an 80% notification for a Cost and Usage budget with a 90% notification.

```
aws budgets update-notification \
    --account-id {{123456789012}} \
    --budget-name {{"Example Budget"}} \
    --old-notification {{NotificationType=ACTUAL,ComparisonOperator=GREATER_THAN,Threshold=80,ThresholdType=PERCENTAGE}} \
    --new-notification {{NotificationType=ACTUAL,ComparisonOperator=GREATER_THAN,Threshold=90,ThresholdType=PERCENTAGE}}
```
This command produces no output.
For more information, see [Editing a budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-edit.html) in the *AWS Cost Management User Guide*.
+  For API details, see [UpdateNotification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/update-notification.html) in *AWS CLI Command Reference*.

## update-subscriber

<a name="budgets_UpdateSubscriber_cli_topic"></a>

The following code example shows how to use update-subscriber.

AWS CLI
To replace a subscriber for a Cost and Usage budget
The following update-subscriber example replaces the subscriber for a Cost and Usage budget.

```
aws budgets update-subscriber \
    --account-id {{123456789012}} \
    --budget-name {{"Example Budget"}} \
    --notification {{NotificationType=ACTUAL,ComparisonOperator=GREATER_THAN,Threshold=80,ThresholdType=PERCENTAGE}} \
    --old-subscriber {{SubscriptionType=EMAIL,Address=example@example.com}} \
    --new-subscriber {{SubscriptionType=EMAIL,Address=example2@example.com}}
```
This command produces no output.
For more information, see [Editing a budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-edit.html) in the *AWS Cost Management User Guide*.
+  For API details, see [UpdateSubscriber](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/update-subscriber.html) in *AWS CLI Command Reference*.
