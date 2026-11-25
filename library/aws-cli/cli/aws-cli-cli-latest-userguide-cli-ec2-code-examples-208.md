---
title: "Amazon EC2 examples using AWS CLI: describe-vpc-endpoint-service-permissions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-vpc-endpoint-service-permissions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-207.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-209.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-vpc-endpoint-service-permissions.

## describe-vpc-endpoint-service-permissions

<a name="ec2_DescribeVpcEndpointServicePermissions_cli_topic"></a>

The following code example shows how to use describe-vpc-endpoint-service-permissions.

AWS CLI
To describe endpoint service permissions
The following describe-vpc-endpoint-service-permissions example describes the permissions for the specified endpoint service.

```
aws ec2 describe-vpc-endpoint-service-permissions \
    --service-id {{vpce-svc-03d5ebb7d9579a2b3}}
```
Output:

```
{
    "AllowedPrincipals": [
        {
            "PrincipalType": "Account",
            "Principal": "arn:aws:iam::123456789012:root"
        }
    ]
}
```
For more information, see [Manage permissions](https://docs.aws.amazon.com/vpc/latest/privatelink/configure-endpoint-service.html#add-remove-permissions) in the *AWS PrivateLink User Guide*.
+  For API details, see [DescribeVpcEndpointServicePermissions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-vpc-endpoint-service-permissions.html) in *AWS CLI Command Reference*.

## describe-vpc-endpoint-services

<a name="ec2_DescribeVpcEndpointServices_cli_topic"></a>

The following code example shows how to use describe-vpc-endpoint-services.

AWS CLI
Example 1: To describe all VPC endpoint services
The following describe-vpc-endpoint-services example lists all VPC endpoint services for an AWS Region.

```
aws ec2 describe-vpc-endpoint-services
```
Output:

## describe-vpc-endpoint-services (cont. 1)

```
{
    "ServiceDetails": [
        {
            "ServiceType": [
                {
                    "ServiceType": "Gateway"
                }
            ],
            "AcceptanceRequired": false,
            "ServiceName": "com.amazonaws.us-west-2.dynamodb",
            "VpcEndpointPolicySupported": true,
            "Owner": "amazon",
            "AvailabilityZones": [
                "us-west-2a",
                "us-west-2b",
                "us-west-2c",
                "us-west-2d"
            ],
            "BaseEndpointDnsNames": [
                "dynamodb.us-west-2.amazonaws.com"
            ]
        },
        {
            "ServiceType": [
                {
                    "ServiceType": "Interface"
                }
            ],
            "PrivateDnsName": "ec2.us-west-2.amazonaws.com",
            "ServiceName": "com.amazonaws.us-west-2.ec2",
            "VpcEndpointPolicySupported": false,
            "Owner": "amazon",
            "AvailabilityZones": [
                "us-west-2a",
                "us-west-2b",
                "us-west-2c",
                "us-west-2d"
            ],
            "AcceptanceRequired": false,
            "BaseEndpointDnsNames": [
                "ec2.us-west-2.vpce.amazonaws.com"
            ]
        },
        {
            "ServiceType": [
                {
                    "ServiceType": "Interface"
                }
            ],
            "PrivateDnsName": "ssm.us-west-2.amazonaws.com",
            "ServiceName": "com.amazonaws.us-west-2.ssm",
            "VpcEndpointPolicySupported": true,
            "Owner": "amazon",
            "AvailabilityZones": [
                "us-west-2a",
                "us-west-2b",
                "us-west-2c",
                "us-west-2d"
            ],
            "AcceptanceRequired": false,
            "BaseEndpointDnsNames": [
                "ssm.us-west-2.vpce.amazonaws.com"
            ]
        }
    ],
    "ServiceNames": [
        "com.amazonaws.us-west-2.dynamodb",
        "com.amazonaws.us-west-2.ec2",
        "com.amazonaws.us-west-2.ec2messages",
        "com.amazonaws.us-west-2.elasticloadbalancing",
        "com.amazonaws.us-west-2.kinesis-streams",
        "com.amazonaws.us-west-2.s3",
        "com.amazonaws.us-west-2.ssm"
    ]
}
```
