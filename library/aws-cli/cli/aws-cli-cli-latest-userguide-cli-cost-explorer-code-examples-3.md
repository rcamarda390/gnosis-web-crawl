---
title: "Cost Explorer Service examples using AWS CLI: get-reservation-coverage (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cost-explorer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Cost Explorer Service examples using AWS CLI: get-reservation-coverage (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cost-explorer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cost-explorer-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cost-explorer-code-examples-4.md
---

# Cost Explorer Service examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cost-explorer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cost Explorer Service examples using AWS CLI: get-reservation-coverage (cont. 1).

## get-reservation-coverage (cont. 1)

```
{
    "CoveragesByTime": [
        {
            "TimePeriod": {
                "Start": "2017-07-01",
                "End": "2017-10-01"
            },
            "Groups": [
                {
                    "Attributes": {
                        "region": "us-west-2"
                    },
                    "Coverage": {
                        "CoverageHours": {
                            "OnDemandHours": "3000",
                            "ReservedHours": "1000",
                            "TotalRunningHours": "4000",
                            "CoverageHoursPercentage": "25"
                        }
                    }
                }
            ],
            "Total": {
                "CoverageHours": {
                    "OnDemandHours": "3000",
                    "ReservedHours": "1000",
                    "TotalRunningHours": "4000",
                    "CoverageHoursPercentage": "25"
                }
            }
        }
    ],
    "Total": {
        "CoverageHours": {
            "OnDemandHours": "3000",
            "ReservedHours": "1000",
            "TotalRunningHours": "4000",
            "CoverageHoursPercentage": "25"
        }
    }
}
```
For more information, see [Understanding reservations in Cost Explorer](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-ris.html) in the *AWS Cost Management User Guide*.
+  For API details, see [GetReservationCoverage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ce/get-reservation-coverage.html) in *AWS CLI Command Reference*.

## get-reservation-purchase-recommendation

<a name="cost-explorer_GetReservationPurchaseRecommendation_cli_topic"></a>

The following code example shows how to use get-reservation-purchase-recommendation.

AWS CLI
To retrieve the reservation recommendations for Partial Upfront EC2 RIs with a three year term
The following get-reservation-purchase-recommendation example retrieves recommendations for Partial Upfront EC2 instances with a three-year term, based on the last 60 days of EC2 usage.

```
aws ce get-reservation-purchase-recommendation \
    --service {{"Amazon Redshift"}} \
    --lookback-period-in-days {{SIXTY_DAYS}} \
    --term-in-years {{THREE_YEARS}} \
    --payment-option {{PARTIAL_UPFRONT}}
```
Output:

```
{
    "Recommendations": [],
    "Metadata": {
        "GenerationTimestamp": "2018-08-08T15:20:57Z",
        "RecommendationId": "00d59dde-a1ad-473f-8ff2-iexample3330b"
    }
}
```
For more information, see [Accessing reservation recommendations](https://docs.aws.amazon.com/cost-management/latest/userguide/ri-recommendations.html) in the *AWS Cost Management User Guide*.
+  For API details, see [GetReservationPurchaseRecommendation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ce/get-reservation-purchase-recommendation.html) in *AWS CLI Command Reference*.
