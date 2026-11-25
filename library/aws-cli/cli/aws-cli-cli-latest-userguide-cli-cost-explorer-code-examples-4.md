---
title: "Cost Explorer Service examples using AWS CLI: get-reservation-utilization"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cost-explorer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Cost Explorer Service examples using AWS CLI: get-reservation-utilization."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cost-explorer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cost-explorer-code-examples-3.md
---

# Cost Explorer Service examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cost-explorer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cost Explorer Service examples using AWS CLI: get-reservation-utilization.

## get-reservation-utilization

<a name="cost-explorer_GetReservationUtilization_cli_topic"></a>

The following code example shows how to use get-reservation-utilization.

AWS CLI
To retrieve the reservation utilization for your account
The following get-reservation-utilization example retrieves the RI utilization for all t2.nano instance types from 2018-03-01 to 2018-08-01 for the account.

```
aws ce get-reservation-utilization \
    --time-period {{Start=2018-03-01,End=2018-08-01}} \
    --filter {{file://filters.json}}
```
Contents of filters.json:

```
{
    "Dimensions": {
        "Key": "INSTANCE_TYPE",
        "Values": [
            "t2.nano"
        ]
    }
}
```
Output:

```
{
    "Total": {
        "TotalAmortizedFee": "0",
        "UtilizationPercentage": "0",
        "PurchasedHours": "0",
        "NetRISavings": "0",
        "TotalActualHours": "0",
        "AmortizedRecurringFee": "0",
        "UnusedHours": "0",
        "TotalPotentialRISavings": "0",
        "OnDemandCostOfRIHoursUsed": "0",
        "AmortizedUpfrontFee": "0"
    },
    "UtilizationsByTime": []
}
```
For more information, see [Understanding reservations in Cost Explorer](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-ris.html) in the *AWS Cost Management User Guide*.
+  For API details, see [GetReservationUtilization](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ce/get-reservation-utilization.html) in *AWS CLI Command Reference*.

## get-tags

<a name="cost-explorer_GetTags_cli_topic"></a>

The following code example shows how to use get-tags.

AWS CLI
To retrieve keys and values for a cost allocation tag
The following get-tags example retrieves all cost allocation tags with a key of "Project" and a value that contains "secretProject".

```
aws ce get-tags \
    --search-string {{secretProject}} \
    --time-period {{Start=2017-01-01,End=2017-05-18}} \
    --tag-key {{Project}}
```
Output:

```
{
    "ReturnSize": 2,
    "Tags": [
        "secretProject1",
        "secretProject2"
    ],
    "TotalSize": 2
}
```
For more information, see [Organizing and tracking costs using AWS cost allocation tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the *AWS Billing User Guide*.
+  For API details, see [GetTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ce/get-tags.html) in *AWS CLI Command Reference*.
