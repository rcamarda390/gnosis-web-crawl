---
title: "Amazon EC2 examples using AWS CLI: describe-reserved-instances"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-reserved-instances."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-174.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-176.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-reserved-instances.

## describe-reserved-instances

<a name="ec2_DescribeReservedInstances_cli_topic"></a>

The following code example shows how to use describe-reserved-instances.

AWS CLI
Example 1: To describe your Reserved Instances
The following describe-reserved-instances example describes the Reserved Instances that you own.

```
aws ec2 describe-reserved-instances
```
Output:

```
{
    "ReservedInstances": [
        {
            "ReservedInstancesId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "OfferingType": "No Upfront",
            "AvailabilityZone": "us-west-2c",
            "End": "2016-08-14T21:34:34.000Z",
            "ProductDescription": "Linux/UNIX",
            "UsagePrice": 0.00,
            "RecurringCharges": [
                {
                    "Amount": 0.104,
                    "Frequency": "Hourly"
                }
            ],
            "Start": "2015-08-15T21:34:35.086Z",
            "State": "active",
            "FixedPrice": 0.0,
            "CurrencyCode": "USD",
            "Duration": 31536000,
            "InstanceTenancy": "default",
            "InstanceType": "m3.medium",
            "InstanceCount": 2
        }
    ]
}
```
For more information, see [Reserved Instances for Amazon EC2 overview](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-reserved-instances.html) in the *Amazon EC2 User Guide*.
Example 2: To describe your Reserved Instances using filters
The following describe-reserved-instances example filters the response to include only three-year, t2.micro Linux/UNIX Reserved Instances in us-west-2c.

```
aws ec2 describe-reserved-instances \
    --filters {{Name=duration,Values=94608000}} {{Name=instance-type,Values=t2.micro}} {{Name=product-description,Values=Linux/UNIX}} {{Name=availability-zone,Values=us-west-2c}}
```
Output:

## describe-reserved-instances (cont. 1)

```
{
    "ReservedInstances": [
        {
            "ReservedInstancesId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "OfferingType": "All Upfront",
            "AvailabilityZone": "us-west-2c",
            "End": "2018-03-26T21:34:34.000Z",
            "ProductDescription": "Linux/UNIX",
            "UsagePrice": 0.00,
            "RecurringCharges": [],
            "Start": "2015-03-27T21:34:35.848Z",
            "State": "active",
            "FixedPrice": 151.0,
            "CurrencyCode": "USD",
            "Duration": 94608000,
            "InstanceTenancy": "default",
            "InstanceType": "t2.micro",
            "InstanceCount": 1
        }
    ]
}
```
For more information, see [Reserved Instances for Amazon EC2 overview](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-reserved-instances.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeReservedInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-reserved-instances.html) in *AWS CLI Command Reference*.

## describe-route-tables

<a name="ec2_DescribeRouteTables_cli_topic"></a>

The following code example shows how to use describe-route-tables.

AWS CLI
To describe your route tables
The following describe-route-tables example retrieves the details about your route tables.

```
aws ec2 describe-route-tables
```
Output:
