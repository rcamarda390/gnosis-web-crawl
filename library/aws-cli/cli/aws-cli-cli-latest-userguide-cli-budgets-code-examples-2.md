---
title: "AWS Budgets examples using AWS CLI: create-subscriber"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_budgets_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Budgets examples using AWS CLI: create-subscriber."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-budgets-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-budgets-code-examples-3.md
---

# AWS Budgets examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_budgets_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Budgets examples using AWS CLI: create-subscriber.

## create-subscriber

<a name="budgets_CreateSubscriber_cli_topic"></a>

The following code example shows how to use create-subscriber.

AWS CLI
To create a subscriber for a notification associated with a Cost and Usage budget
The following create-subscriber example creates a subscriber for the specified notification.

```
aws budgets create-subscriber \
    --account-id {{123456789012}} \
    --budget-name {{"Example Budget"}} \
    --notification {{NotificationType=ACTUAL,ComparisonOperator=GREATER_THAN,Threshold=80,ThresholdType=PERCENTAGE}} \
    --subscriber {{SubscriptionType=EMAIL,Address=example@example.com}}
```
This command produces no output.
For more information, see [Editing a budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-edit.html) in the *AWS Cost Management User Guide*.
+  For API details, see [CreateSubscriber](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/create-subscriber.html) in *AWS CLI Command Reference*.

## delete-budget

<a name="budgets_DeleteBudget_cli_topic"></a>

The following code example shows how to use delete-budget.

AWS CLI
To delete a Cost and Usage budget
The following delete-budget example deletes the specified Cost and Usage budget.

```
aws budgets delete-budget \
    --account-id {{123456789012}} \
    --budget-name {{"Example Budget"}}
```
This command produces no output.
For more information, see [Deleting a budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-delete.html) in the *AWS Cost Management User Guide*.
+  For API details, see [DeleteBudget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/delete-budget.html) in *AWS CLI Command Reference*.

## delete-notification

<a name="budgets_DeleteNotification_cli_topic"></a>

The following code example shows how to use delete-notification.

AWS CLI
To delete a notification from a budget
The following delete-notification example deletes the specified notification from the specified budget.

```
aws budgets delete-notification \
    --account-id {{123456789012}} \
    --budget-name {{"Example Budget"}} \
    --notification {{NotificationType=ACTUAL,ComparisonOperator=GREATER_THAN,Threshold=80,ThresholdType=PERCENTAGE}}
```
This command produces no output.
For more information, see [Editing a budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-edit.html) in the *AWS Cost Management User Guide*.
+  For API details, see [DeleteNotification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/delete-notification.html) in *AWS CLI Command Reference*.

## delete-subscriber

<a name="budgets_DeleteSubscriber_cli_topic"></a>

The following code example shows how to use delete-subscriber.

AWS CLI
To delete a subscriber from a notification
The following delete-subscriber example deletes the specified subscriber from the specified notification.

```
aws budgets delete-subscriber \
    --account-id {{123456789012}} \
    --budget-name {{"Example Budget"}} \
    --notification {{NotificationType=ACTUAL,ComparisonOperator=GREATER_THAN,Threshold=80,ThresholdType=PERCENTAGE}} \
    --subscriber {{SubscriptionType=EMAIL,Address=example@example.com}}
```
This command produces no output.
For more information, see [Editing a budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-edit.html) in the *AWS Cost Management User Guide*.
+  For API details, see [DeleteSubscriber](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/delete-subscriber.html) in *AWS CLI Command Reference*.
