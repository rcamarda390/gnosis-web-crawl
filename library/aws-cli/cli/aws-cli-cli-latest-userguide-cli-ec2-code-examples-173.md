---
title: "Amazon EC2 examples using AWS CLI: describe-reserved-instances-listings"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-reserved-instances-listings."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-172.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-174.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-reserved-instances-listings.

## describe-reserved-instances-listings

<a name="ec2_DescribeReservedInstancesListings_cli_topic"></a>

The following code example shows how to use describe-reserved-instances-listings.

AWS CLI
To describe a Reserved Instance listing
The following describe-reserved-instances-listings example retrieves information about the specified Reserved Instance listing.

```
aws ec2 describe-reserved-instances-listings \
    --reserved-instances-listing-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Sell Reserved Instances for Amazon EC2 in the Reserved Instance Marketplace](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-general.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeReservedInstancesListings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-reserved-instances-listings.html) in *AWS CLI Command Reference*.

## describe-reserved-instances-modifications

<a name="ec2_DescribeReservedInstancesModifications_cli_topic"></a>

The following code example shows how to use describe-reserved-instances-modifications.

AWS CLI
To describe Reserved Instances modifications
The following describe-reserved-instances-modifications example describes all the Reserved Instances modification requests that have been submitted for your account.

```
aws ec2 describe-reserved-instances-modifications
```
Output:

## describe-reserved-instances-modifications (cont. 1)

```
{
    "ReservedInstancesModifications": [
        {
            "Status": "fulfilled",
            "ModificationResults": [
                {
                    "ReservedInstancesId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                    "TargetConfiguration": {
                        "AvailabilityZone": "us-west-2b",
                        "InstanceType": "m1.large",
                        "InstanceCount": 3
                    }
                },
                {
                    "ReservedInstancesId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                    "TargetConfiguration": {
                        "AvailabilityZone": "us-west-2d",
                        "InstanceType": "m1.xlarge",
                        "InstanceCount": 1
                    }
                }
            ],
            "EffectiveDate": "2015-08-12T17:00:00.000Z",
            "CreateDate": "2015-08-12T17:52:52.630Z",
            "UpdateDate": "2015-08-12T18:08:06.698Z",
            "ClientToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "ReservedInstancesModificationId": "rimod-d3ed4335-b1d3-4de6-ab31-0f13aaf46687",
            "ReservedInstancesIds": [
                {
                    "ReservedInstancesId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"
                }
            ]
        }
    ]
}
```
For more information, see [Modify Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-modifying.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeReservedInstancesModifications](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-reserved-instances-modifications.html) in *AWS CLI Command Reference*.

## describe-reserved-instances-offerings

<a name="ec2_DescribeReservedInstancesOfferings_cli_topic"></a>

The following code example shows how to use describe-reserved-instances-offerings.

AWS CLI
Example 1: To describe Reserved Instances offerings
The following describe-reserved-instances-offerings example describes all Reserved Instances available for purchase in the region.

```
aws ec2 describe-reserved-instances-offerings
```
Output:
