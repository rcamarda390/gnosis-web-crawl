---
title: "Amazon EC2 examples using AWS CLI: get-reserved-instances-exchange-quote (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: get-reserved-instances-exchange-quote (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-246.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-248.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: get-reserved-instances-exchange-quote (cont. 1).

## get-reserved-instances-exchange-quote (cont. 1)

```
{
    "CurrencyCode": "USD",
    "ReservedInstanceValueSet": [
        {
            "ReservedInstanceId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "ReservationValue": {
                "RemainingUpfrontValue": "0.000000",
                "HourlyPrice": "0.027800",
                "RemainingTotalValue": "730.556200"
            }
        }
    ],
    "PaymentDue": "424.983828",
    "TargetConfigurationValueSet": [
        {
            "TargetConfiguration": {
                "InstanceCount": 5,
                "OfferingId": "6fea5434-b379-434c-b07b-a7abexample"
            },
            "ReservationValue": {
                "RemainingUpfrontValue": "424.983828",
                "HourlyPrice": "0.016000",
                "RemainingTotalValue": "845.447828"
            }
        }
    ],
    "IsValidExchange": true,
    "OutputReservedInstancesWillExpireAt": "2020-10-01T13:03:39Z",
    "ReservedInstanceValueRollup": {
        "RemainingUpfrontValue": "0.000000",
        "HourlyPrice": "0.027800",
        "RemainingTotalValue": "730.556200"
    },
    "TargetConfigurationValueRollup": {
        "RemainingUpfrontValue": "424.983828",
        "HourlyPrice": "0.016000",
        "RemainingTotalValue": "845.447828"
    }
}
```
For more information, see [Exchange Convertible Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-convertible-exchange.html) in the *Amazon EC2 User Guide*.
+  For API details, see [GetReservedInstancesExchangeQuote](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-reserved-instances-exchange-quote.html) in *AWS CLI Command Reference*.

## get-security-groups-for-vpc

<a name="ec2_GetSecurityGroupsForVpc_cli_topic"></a>

The following code example shows how to use get-security-groups-for-vpc.

AWS CLI
To view security groups that can be associated with network interfaces in a specified VPC.
The following get-security-groups-for-vpc example shows the security groups that can be associated with network interfaces in the VPC.

```
aws ec2 get-security-groups-for-vpc \
    --vpc-id {{vpc-6c31a611}}
```
Output:

```
{
    "SecurityGroupForVpcs": [
        {
            "Description": "launch-wizard-36 created 2022-08-29T15:59:35.338Z",
            "GroupName": "launch-wizard-36",
            "OwnerId": "123456789012",
            "GroupId": "sg-007e0c3027ee885f5",
            "Tags": [],
            "PrimaryVpcId": "vpc-6c31a611"
        },
        {
            "Description": "launch-wizard-18 created 2024-01-19T20:22:27.527Z",
            "GroupName": "launch-wizard-18",
            "OwnerId": "123456789012",
            "GroupId": "sg-0147193bef51c9eef",
            "Tags": [],
            "PrimaryVpcId": "vpc-6c31a611"
        }
    ]
}
```
For more information, see [Associate security groups with multiple VPCs](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-assoc.html) in the *Amazon VPC User Guide*.
+  For API details, see [GetSecurityGroupsForVpc](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-security-groups-for-vpc.html) in *AWS CLI Command Reference*.

## get-serial-console-access-status

<a name="ec2_GetSerialConsoleAccessStatus_cli_topic"></a>

The following code example shows how to use get-serial-console-access-status.

AWS CLI
To view the status of account access to the serial console
The following get-serial-console-access-status example determines whether serial console access is enabled for your account.

```
aws ec2 get-serial-console-access-status
```
Output:

```
{
    "SerialConsoleAccessEnabled": true
}
```
For more information, see [EC2 Serial Console](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-serial-console.html) in the *Amazon EC2 User Guide*.
+  For API details, see [GetSerialConsoleAccessStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-serial-console-access-status.html) in *AWS CLI Command Reference*.
