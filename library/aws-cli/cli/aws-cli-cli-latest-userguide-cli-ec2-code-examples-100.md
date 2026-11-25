---
title: "Amazon EC2 examples using AWS CLI: deregister-transit-gateway-multicast-group-sources"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: deregister-transit-gateway-multicast-group-sources."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-99.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-101.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: deregister-transit-gateway-multicast-group-sources.

## deregister-transit-gateway-multicast-group-sources

<a name="ec2_DeregisterTransitGatewayMulticastGroupSources_cli_topic"></a>

The following code example shows how to use deregister-transit-gateway-multicast-group-sources.

AWS CLI
To deregister a source from the transit gateway multicast group
The following deregister-transit-gateway-multicast-group-sources example deregisters the specified network interface group source from the multicast group.

```
aws ec2 deregister-transit-gateway-multicast-group-sources \
    --transit-gateway-multicast-domain-id {{tgw-mcast-domain-0c4905cef79d6e597}} \
    --group-ip-address {{224.0.1.0}} \
    --network-interface-ids {{eni-07f290fc3c090cbae}}
```
Output:

```
{
    "DeregisteredMulticastGroupSources": {
        "TransitGatewayMulticastDomainId": "tgw-mcast-domain-0c4905cef79d6e597",
        "DeregisteredNetworkInterfaceIds": [
            "eni-07f290fc3c090cbae"
        ],
        "GroupIpAddress": "224.0.1.0"
    }
}
```
For more information, see [Deregister sources from a multicast group in AWS Transit Gateway](https://docs.aws.amazon.com/vpc/latest/tgw/remove-source-multicast-group.html) in the *AWS Transit Gateways User Guide*.
+  For API details, see [DeregisterTransitGatewayMulticastGroupSources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/deregister-transit-gateway-multicast-group-sources.html) in *AWS CLI Command Reference*.

## describe-account-attributes

<a name="ec2_DescribeAccountAttributes_cli_topic"></a>

The following code example shows how to use describe-account-attributes.

AWS CLI
Example 1: To describe all the attributes for your AWS account
The following describe-account-attributes example describes the attributes for your AWS account.

```
aws ec2 describe-account-attributes
```
Output:

## describe-account-attributes (cont. 1)

```
{
    "AccountAttributes": [
        {
            "AttributeName": "vpc-max-security-groups-per-interface",
            "AttributeValues": [
                {
                    "AttributeValue": "5"
                }
            ]
        },
        {
            "AttributeName": "max-instances",
            "AttributeValues": [
                {
                    "AttributeValue": "20"
                }
            ]
        },
        {
            "AttributeName": "supported-platforms",
            "AttributeValues": [
                {
                    "AttributeValue": "EC2"
                },
                {
                    "AttributeValue": "VPC"
                }
            ]
        },
        {
            "AttributeName": "default-vpc",
            "AttributeValues": [
                {
                    "AttributeValue": "none"
                }
            ]
        },
        {
            "AttributeName": "max-elastic-ips",
            "AttributeValues": [
                {
                    "AttributeValue": "5"
                }
            ]
        },
        {
            "AttributeName": "vpc-max-elastic-ips",
            "AttributeValues": [
                {
                    "AttributeValue": "5"
                }
            ]
        }
    ]
}
```
For more information, see [Amazon EC2 service quotas](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-resource-limits.html) in the *Amazon EC2 User Guide*.
Example 2: To describe a single attribute for your AWS account
The following describe-account-attributes example describes the supported-platforms attribute for your AWS account.

```
aws ec2 describe-account-attributes \
    --attribute-names {{supported-platforms}}
```
Output:
