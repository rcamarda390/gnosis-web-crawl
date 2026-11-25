---
title: "AWS Budgets examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_budgets_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Budgets examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-budgets-code-examples-2.md
---

# AWS Budgets examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_budgets_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Budgets examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS Budgets.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-budget

<a name="budgets_CreateBudget_cli_topic"></a>

The following code example shows how to use create-budget.

AWS CLI
To create a Cost and Usage budget
The following create-budget example creates a Cost and Usage budget.

```
aws budgets create-budget \
    --account-id {{123456789012}} \
    --budget {{file://budget.json}} \
    --notifications-with-subscribers {{file://notifications-with-subscribers.json}}
```
Contents of budget.json:

```
{
    "BudgetLimit": {
        "Amount": "100",
        "Unit": "USD"
    },
    "BudgetName": "Example Tag Budget",
    "BudgetType": "COST",
    "CostFilters": {
        "TagKeyValue": [
            "user:Key$value1",
            "user:Key$value2"
        ]
    },
    "CostTypes": {
        "IncludeCredit": true,
        "IncludeDiscount": true,
        "IncludeOtherSubscription": true,
        "IncludeRecurring": true,
        "IncludeRefund": true,
        "IncludeSubscription": true,
        "IncludeSupport": true,
        "IncludeTax": true,
        "IncludeUpfront": true,
        "UseBlended": false
    },
    "TimePeriod": {
        "Start": 1477958399,
        "End": 3706473600
    },
    "TimeUnit": "MONTHLY"
}
```
This command produces no output.
Contents of notifications-with-subscribers.json:

```
[
    {
        "Notification": {
            "ComparisonOperator": "GREATER_THAN",
            "NotificationType": "ACTUAL",
            "Threshold": 80,
            "ThresholdType": "PERCENTAGE"
        },
        "Subscribers": [
            {
                "Address": "example@example.com",
                "SubscriptionType": "EMAIL"
            }
        ]
    }
]
```
For more information, see [Creating a budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-create.html) in the *AWS Cost Management User Guide*.
+  For API details, see [CreateBudget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/create-budget.html) in *AWS CLI Command Reference*.

## create-notification

<a name="budgets_CreateNotification_cli_topic"></a>

The following code example shows how to use create-notification.

AWS CLI
To create a notification for the specified Cost and Usage budget
The following create-notification example creates a notification for the specified Cost and Usage budget.

```
aws budgets create-notification \
    --account-id {{123456789012}} \
    --budget-name {{"Example Budget"}} \
    --notification {{NotificationType=ACTUAL,ComparisonOperator=GREATER_THAN,Threshold=80,ThresholdType=PERCENTAGE}} \
    --subscribers {{SubscriptionType=EMAIL,Address=example@example.com}}
```
This command produces no output.
For more information, see [Editing a budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-edit.html) in the *AWS Cost Management User Guide*.
+  For API details, see [CreateNotification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/create-notification.html) in *AWS CLI Command Reference*.
