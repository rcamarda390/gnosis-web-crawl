---
title: "Amazon EC2 examples using AWS CLI: describe-classic-link-instances"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-classic-link-instances."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-107.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-109.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-classic-link-instances.

## describe-classic-link-instances

<a name="ec2_DescribeClassicLinkInstances_cli_topic"></a>

The following code example shows how to use describe-classic-link-instances.

AWS CLI
To describe linked EC2-Classic instances
The following describe-classic-link-instances example lists all of your linked EC2-Classic instances.

```
aws ec2 describe-classic-link-instances
```
Output:

```
{
    "Instances": [
        {
            "InstanceId": "i-1234567890abcdef0",
            "VpcId": "vpc-88888888",
            "Groups": [
                {
                    "GroupId": "sg-11122233"
                }
            ],
            "Tags": [
                {
                    "Value": "ClassicInstance",
                    "Key": "Name"
                }
            ]
        },
        {
            "InstanceId": "i-0598c7d356eba48d7",
            "VpcId": "vpc-12312312",
            "Groups": [
                {
                    "GroupId": "sg-aabbccdd"
                }
            ],
            "Tags": [
                {
                    "Value": "ClassicInstance2",
                    "Key": "Name"
                }
            ]
        }
    ]
}
```
The following describe-classic-link-instances example lists all of your linked EC2-Classic instances, and filters the response to include only instances that are linked to VPC vpc-88888888.

```
aws ec2 describe-classic-link-instances \
    --filters {{"Name=vpc-id,Values=vpc-88888888"}}
```
Output:

## describe-classic-link-instances (cont. 1)

```
{
    "Instances": [
        {
            "InstanceId": "i-1234567890abcdef0",
            "VpcId": "vpc-88888888",
            "Groups": [
                {
                    "GroupId": "sg-11122233"
                }
            ],
            "Tags": [
                {
                    "Value": "ClassicInstance",
                    "Key": "Name"
                }
            ]
        }
    ]
}
```
+  For API details, see [DescribeClassicLinkInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-classic-link-instances.html) in *AWS CLI Command Reference*.

## describe-client-vpn-authorization-rules

<a name="ec2_DescribeClientVpnAuthorizationRules_cli_topic"></a>

The following code example shows how to use describe-client-vpn-authorization-rules.

AWS CLI
To describe the authorization rules for a Client VPN endpoint
The following describe-client-vpn-authorization-rules example displays details about the authorization rules for the specified Client VPN endpoint.

```
aws ec2 describe-client-vpn-authorization-rules \
    --client-vpn-endpoint-id {{cvpn-endpoint-123456789abcabcde}}
```
Output:

```
{
    "AuthorizationRules": [
        {
            "ClientVpnEndpointId": "cvpn-endpoint-123456789abcabcde",
            "GroupId": "",
            "AccessAll": true,
            "DestinationCidr": "0.0.0.0/0",
            "Status": {
                "Code": "active"
            }
        }
    ]
}
```
For more information, see [Authorization Rules](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-rules.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [DescribeClientVpnAuthorizationRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-client-vpn-authorization-rules.html) in *AWS CLI Command Reference*.

## describe-client-vpn-connections

<a name="ec2_DescribeClientVpnConnections_cli_topic"></a>

The following code example shows how to use describe-client-vpn-connections.

AWS CLI
To describe the connections to a Client VPN endpoint
The following describe-client-vpn-connections example displays details about the client connections to the specified Client VPN endpoint.

```
aws ec2 describe-client-vpn-connections \
    --client-vpn-endpoint-id {{cvpn-endpoint-123456789abcabcde}}
```
Output:
