---
title: "Amazon EC2 examples using AWS CLI: cancel-reserved-instances-listing"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: cancel-reserved-instances-listing."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-20.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-22.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: cancel-reserved-instances-listing.

## cancel-reserved-instances-listing

<a name="ec2_CancelReservedInstancesListing_cli_topic"></a>

The following code example shows how to use cancel-reserved-instances-listing.

AWS CLI
To cancel a Reserved Instance listing
The following cancel-reserved-instances-listing example cancels the specified Reserved Instance listing.

```
aws ec2 cancel-reserved-instances-listing \
    --reserved-instances-listing-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

## cancel-reserved-instances-listing (cont. 1)

```
{
    "ReservedInstancesListings": [
        {
            "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "CreateDate": "2024-05-14T18:12:30.000Z",
            "InstanceCounts": [
                {
                    "InstanceCount": 0,
                    "State": "available"
                },
                {
                    "InstanceCount": 0,
                    "State": "sold"
                },
                {
                    "InstanceCount": 3,
                    "State": "cancelled"
                },
                {
                    "InstanceCount": 0,
                    "State": "pending"
                }
            ],
            "PriceSchedules": [
                {
                    "Active": false,
                    "CurrencyCode": "USD",
                    "Price": 25.5,
                    "Term": 11
                }
            ],
            "ReservedInstancesId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "ReservedInstancesListingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Status": "cancelled",
            "StatusMessage": "cancelled",
            "Tags": [],
            "UpdateDate": "2024-05-15T09:24:51.000Z"
        }
    ]
}
```
For more information, see [Sell Reserved Instances for Amazon EC2 in the Reserved Instance Marketplace](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-general.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CancelReservedInstancesListing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/cancel-reserved-instances-listing.html) in *AWS CLI Command Reference*.

## cancel-spot-fleet-requests

<a name="ec2_CancelSpotFleetRequests_cli_topic"></a>

The following code example shows how to use cancel-spot-fleet-requests.

AWS CLI
Example 1: To cancel a Spot fleet request and terminate the associated instances
The following cancel-spot-fleet-requests example cancels a Spot Fleet request and terminates the associated On-Demand Instances and Spot Instances.

```
aws ec2 cancel-spot-fleet-requests \
    --spot-fleet-request-ids {{sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE}} \
    --terminate-instances
```
Output:

```
{
    "SuccessfulFleetRequests": [
        {
            "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE",
            "CurrentSpotFleetRequestState": "cancelled_terminating",
            "PreviousSpotFleetRequestState": "active"
        }
    ],
    "UnsuccessfulFleetRequests": []
}
```
Example 2: To cancel a Spot fleet request without terminating the associated instances
The following cancel-spot-fleet-requests example cancels a Spot Fleet request without terminating the associated On-Demand Instances and Spot Instances.

```
aws ec2 cancel-spot-fleet-requests \
    --spot-fleet-request-ids {{sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE}} \
    --no-terminate-instances
```
Output:

```
{
    "SuccessfulFleetRequests": [
        {
            "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE",
            "CurrentSpotFleetRequestState": "cancelled_running",
            "PreviousSpotFleetRequestState": "active"
        }
    ],
    "UnsuccessfulFleetRequests": []
}
```
For more information, see [Cancel a Spot Fleet request](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cancel-spot-fleet.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CancelSpotFleetRequests](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/cancel-spot-fleet-requests.html) in *AWS CLI Command Reference*.
