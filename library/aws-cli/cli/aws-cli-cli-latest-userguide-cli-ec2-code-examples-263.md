---
title: "Amazon EC2 examples using AWS CLI: modify-instance-capacity-reservation-attributes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-instance-capacity-reservation-attributes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-262.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-264.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-instance-capacity-reservation-attributes.

## modify-instance-capacity-reservation-attributes

<a name="ec2_ModifyInstanceCapacityReservationAttributes_cli_topic"></a>

The following code example shows how to use modify-instance-capacity-reservation-attributes.

AWS CLI
Example 1: To modify an instance's capacity reservation targeting settings
The following modify-instance-capacity-reservation-attributes example modifies a stopped instance to target a specific capacity reservation.

```
aws ec2 modify-instance-capacity-reservation-attributes \
    --instance-id {{i-EXAMPLE8765abcd4e}} \
    --capacity-reservation-specification '{{CapacityReservationTarget={CapacityReservationId= cr-1234abcd56EXAMPLE }}}'
```
Output:

```
{
    "Return": true
}
```
For more information, see [Modify the Capacity Reservation settings of your instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-modify-instance.html) in the *Amazon EC2 User Guide*.
Example 2: To modify an instance's capacity reservation targeting settings
The following modify-instance-capacity-reservation-attributes example modifies a stopped instance that targets the specified capacity reservation to launch in any capacity reservation that has matching attributes (instance type, platform, Availability Zone) and that has open instance matching criteria.

```
aws ec2 modify-instance-capacity-reservation-attributes \
    --instance-id {{i-EXAMPLE8765abcd4e}} \
    --capacity-reservation-specification '{{CapacityReservationPreference=open}}'
```
Output:

```
{
    "Return": true
}
```
For more information, see [Modify the Capacity Reservation settings of your instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-modify-instance.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyInstanceCapacityReservationAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-instance-capacity-reservation-attributes.html) in *AWS CLI Command Reference*.

## modify-instance-credit-specification

<a name="ec2_ModifyInstanceCreditSpecification_cli_topic"></a>

The following code example shows how to use modify-instance-credit-specification.

AWS CLI
To modify the credit option for CPU usage of an instance
The following modify-instance-credit-specification example modifies the credit option for CPU usage of the specified instance in the specified region to "unlimited". Valid credit options are "standard" and "unlimited".

```
aws ec2 modify-instance-credit-specification \
    --instance-credit-specifications {{"InstanceId=i-1234567890abcdef0,CpuCredits=unlimited"}}
```
Output:

```
{
    "SuccessfulInstanceCreditSpecifications": [
        {
            "InstanceId": "i-1234567890abcdef0"
        }
    ],
    "UnsuccessfulInstanceCreditSpecifications": []
}
```
For more information, see [Configure burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-how-to.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyInstanceCreditSpecification](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-instance-credit-specification.html) in *AWS CLI Command Reference*.
