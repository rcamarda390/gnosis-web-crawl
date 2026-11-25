---
title: "AWS Budgets examples using AWS CLI: describe-notifications-for-budget"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_budgets_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Budgets examples using AWS CLI: describe-notifications-for-budget."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-budgets-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-budgets-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-budgets-code-examples-5.md
---

# AWS Budgets examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_budgets_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Budgets examples using AWS CLI: describe-notifications-for-budget.

## describe-notifications-for-budget

<a name="budgets_DescribeNotificationsForBudget_cli_topic"></a>

The following code example shows how to use describe-notifications-for-budget.

AWS CLI
To retrieve the notifications for a budget
The following describe-notifications-for-budget example retrieves the notifications for a Cost and Usage budget.

```
aws budgets describe-notifications-for-budget \
    --account-id {{123456789012}} \
    --budget-name {{"Example Budget"}} \
    --max-results {{5}}
```
Output:

```
{
    "Notifications": [
        {
            "Threshold": 80.0,
            "ComparisonOperator": "GREATER_THAN",
            "NotificationType": "ACTUAL"
        }
    ]
}
```
For more information, see [Viewing your budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-view.html) in the *AWS Cost Management User Guide*.
+  For API details, see [DescribeNotificationsForBudget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/describe-notifications-for-budget.html) in *AWS CLI Command Reference*.

## describe-subscribers-for-notification

<a name="budgets_DescribeSubscribersForNotification_cli_topic"></a>

The following code example shows how to use describe-subscribers-for-notification.

AWS CLI
To retrieve the subscribers for a budget notification
The following describe-subscribers-for-notification example retrieves the subscribers for a Cost and Usage budget notification.

```
aws budgets describe-subscribers-for-notification \
    --account-id {{123456789012}} \
    --budget-name {{"Example Budget"}} \
    --notification {{NotificationType=ACTUAL,ComparisonOperator=GREATER_THAN,Threshold=80,ThresholdType=PERCENTAGE}} \
    --max-results {{5}}
```
Output:

```
{
    "Subscribers": [
        {
            "SubscriptionType": "EMAIL",
            "Address": "example2@example.com"
        },
        {
            "SubscriptionType": "EMAIL",
            "Address": "example@example.com"
        }
    ]
}
```
For more information, see [Viewing your budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-view.html) in the *AWS Cost Management User Guide*.
+  For API details, see [DescribeSubscribersForNotification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/describe-subscribers-for-notification.html) in *AWS CLI Command Reference*.

## update-budget

<a name="budgets_UpdateBudget_cli_topic"></a>

The following code example shows how to use update-budget.

AWS CLI
To replace a budget for a Cost and Usage budget
The following update-budget example replaces a Cost and Usage budget with a new budget.

```
aws budgets update-budget \
    --account-id {{123456789012}} \
    --new-budget {{file://new-budget.json}}
```
Contents of new-budget.json:

```
{
    "BudgetLimit": {
        "Amount": "100",
        "Unit": "USD"
    },
    "BudgetName": "Example Budget",
    "BudgetType": "COST",
    "CostFilters": {
        "AZ": [
            "us-west-2"
        ]
    },
    "CostTypes": {
        "IncludeCredit": false,
        "IncludeDiscount": true,
        "IncludeOtherSubscription": true,
        "IncludeRecurring": true,
        "IncludeRefund": true,
        "IncludeSubscription": true,
        "IncludeSupport": true,
        "IncludeTax": true,
        "IncludeUpfront": true,
        "UseBlended": false,
        "UseAmortized": true
    },
    "TimePeriod": {
        "Start": 1477958399,
        "End": 3706473600
    },
    "TimeUnit": "MONTHLY"
}
```
This command produces no output.
For more information, see [Editing a budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-edit.html) in the *AWS Cost Management User Guide*.
+  For API details, see [UpdateBudget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/update-budget.html) in *AWS CLI Command Reference*.
