---
title: "AWS Budgets examples using AWS CLI: describe-budget"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_budgets_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Budgets examples using AWS CLI: describe-budget."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-budgets-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-budgets-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-budgets-code-examples-4.md
---

# AWS Budgets examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_budgets_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Budgets examples using AWS CLI: describe-budget.

## describe-budget

<a name="budgets_DescribeBudget_cli_topic"></a>

The following code example shows how to use describe-budget.

AWS CLI
To retrieve a budget associated with an account
The following describe-budget example retrieves the specified Cost and Usage budget.

```
aws budgets describe-budget \
    --account-id {{123456789012}} \
    --budget-name {{"Example Budget"}}
```
Output:

```
{
    "Budget": {
        "CalculatedSpend": {
            "ForecastedSpend": {
                "Amount": "2641.54800000000022919266484677791595458984375",
                "Unit": "USD"
            },
            "ActualSpend": {
                "Amount": "604.4560000000000172803993336856365203857421875",
                "Unit": "USD"
            }
        },
        "BudgetType": "COST",
        "BudgetLimit": {
            "Amount": "100",
            "Unit": "USD"
        },
        "BudgetName": "Example Budget",
        "CostTypes": {
            "IncludeOtherSubscription": true,
            "IncludeUpfront": true,
            "IncludeRefund": true,
            "UseBlended": false,
            "IncludeDiscount": true,
            "UseAmortized": false,
            "IncludeTax": true,
            "IncludeCredit": true,
            "IncludeSupport": true,
            "IncludeRecurring": true,
            "IncludeSubscription": true
        },
        "TimeUnit": "MONTHLY",
        "TimePeriod": {
            "Start": 1477958399.0,
            "End": 3706473600.0
        },
        "CostFilters": {
            "AZ": [
                "us-west-2"
            ]
        }
    }
}
```
For more information, see [Viewing your budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-view.html) in the *AWS Cost Management User Guide*.
+  For API details, see [DescribeBudget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/describe-budget.html) in *AWS CLI Command Reference*.

## describe-budgets

<a name="budgets_DescribeBudgets_cli_topic"></a>

The following code example shows how to use describe-budgets.

AWS CLI
To retrieve the budgets associated with an account
The following describe-budgets example retrieves the Cost and Usage budgets for an account.

```
aws budgets describe-budgets \
    --account-id {{123456789012}} \
    --max-results {{20}}
```
Output:

## describe-budgets (cont. 1)

```
{
    "Budgets": [
        {
            "CalculatedSpend": {
                "ForecastedSpend": {
                    "Amount": "2641.54800000000022919266484677791595458984375",
                    "Unit": "USD"
                },
                "ActualSpend": {
                    "Amount": "604.4560000000000172803993336856365203857421875",
                    "Unit": "USD"
                }
            },
            "BudgetType": "COST",
            "BudgetLimit": {
                "Amount": "100",
                "Unit": "USD"
            },
            "BudgetName": "Example Budget",
            "CostTypes": {
                "IncludeOtherSubscription": true,
                "IncludeUpfront": true,
                "IncludeRefund": true,
                "UseBlended": false,
                "IncludeDiscount": true,
                "UseAmortized": false,
                "IncludeTax": true,
                "IncludeCredit": true,
                "IncludeSupport": true,
                "IncludeRecurring": true,
                "IncludeSubscription": true
            },
            "TimeUnit": "MONTHLY",
            "TimePeriod": {
                "Start": 1477958399.0,
                "End": 3706473600.0
            },
            "CostFilters": {
                "AZ": [
                    "us-west-2"
                ]
            }
        }
    ]
}
```
For more information, see [Viewing your budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-view.html) in the *AWS Cost Management User Guide*.
+  For API details, see [DescribeBudgets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/budgets/describe-budgets.html) in *AWS CLI Command Reference*.
