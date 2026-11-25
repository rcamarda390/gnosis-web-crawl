---
title: "Cost Explorer Service examples using AWS CLI: get-dimension-values"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cost-explorer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Cost Explorer Service examples using AWS CLI: get-dimension-values."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cost-explorer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cost-explorer-code-examples-3.md
---

# Cost Explorer Service examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cost-explorer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cost Explorer Service examples using AWS CLI: get-dimension-values.

## get-dimension-values

<a name="cost-explorer_GetDimensionValues_cli_topic"></a>

The following code example shows how to use get-dimension-values.

AWS CLI
To retrieve the tags for the dimension SERVICE, with a value of "Elastic"
The following get-dimension-values example retrieves the tags for the dimension SERVICE, with a value of "Elastic" for January 01 2017 through May 18 2017.

```
aws ce get-dimension-values \
    --search-string {{Elastic}} \
    --time-period {{Start=2017-01-01,End=2017-05-18}} \
    --dimension {{SERVICE}}
```
Output:

```
{
    "TotalSize": 6,
    "DimensionValues": [
        {
            "Attributes": {},
            "Value": "Amazon ElastiCache"
        },
        {
            "Attributes": {},
            "Value": "EC2 - Other"
        },
        {
            "Attributes": {},
            "Value": "Amazon Elastic Compute Cloud - Compute"
        },
        {
            "Attributes": {},
            "Value": "Amazon Elastic Load Balancing"
        },
        {
            "Attributes": {},
            "Value": "Amazon Elastic MapReduce"
        },
        {
            "Attributes": {},
            "Value": "Amazon Elasticsearch Service"
        }
    ],
    "ReturnSize": 6
}
```
For more information, see [Filtering the data that you want to view](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-filtering.html) in the *AWS Cost Management User Guide*.
+  For API details, see [GetDimensionValues](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ce/get-dimension-values.html) in *AWS CLI Command Reference*.

## get-reservation-coverage

<a name="cost-explorer_GetReservationCoverage_cli_topic"></a>

The following code example shows how to use get-reservation-coverage.

AWS CLI
To retrieve the reservation coverage for EC2 t2.nano instances in the us-west-2 region
The following get-reservation-coverage example retrieves the reservation coverage for EC2 t2.nano instances in the us-west-2 region for July-September of 2017.

```
aws ce get-reservation-coverage \
    --time-period {{Start=2017-07-01,End=2017-10-01}} \
    --group-by {{Type=Dimension,Key=REGION}} \
    --filter {{file://filters.json}}
```
Contents of filters.json:

```
{
    "And": [
        {
            "Dimensions": {
                "Key": "INSTANCE_TYPE",
                "Values": [
                    "t2.nano"
                ]
            }
        },
        {
            "Dimensions": {
                "Key": "REGION",
                "Values": [
                    "us-west-2"
                ]
            }
        }
    ]
}
```
Output:
