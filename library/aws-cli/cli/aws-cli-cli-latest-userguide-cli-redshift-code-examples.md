---
title: "Amazon Redshift examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-2.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon Redshift.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## accept-reserved-node-exchange

<a name="redshift_AcceptReservedNodeExchange_cli_topic"></a>

The following code example shows how to use accept-reserved-node-exchange.

AWS CLI
To accept reserved node exchange
The following accept-reserved-node-exchange example accepts exchange of a DC1 reserved node for a DC2 reserved node.

```
aws redshift accept-reserved-node-exchange \
    --reserved-node-id {{12345678-12ab-12a1-1a2a-12ab-12a12EXAMPLE}} \
    --target-reserved-node-offering-id {{12345678-12ab-12a1-1a2a-12ab-12a12EXAMPLE}}
```
Output:

```
{
    "ExchangedReservedNode": {
        "ReservedNodeId": "12345678-12ab-12a1-1a2a-12ab-12a12EXAMPLE",
        "ReservedNodeOfferingId": "12345678-12ab-12a1-1a2a-12ab-12a12EXAMPLE",
        "NodeType": "dc2.large",
        "StartTime": "2019-12-06T21:17:26Z",
        "Duration": 31536000,
        "FixedPrice": 0.0,
        "UsagePrice": 0.0,
        "CurrencyCode": "USD",
        "NodeCount": 1,
        "State": "exchanging",
        "OfferingType": "All Upfront",
        "RecurringCharges": [
            {
                "RecurringChargeAmount": 0.0,
                "RecurringChargeFrequency": "Hourly"
            }
        ],
        "ReservedNodeOfferingType": "Regular"
    }
}
```
For more information, see [Upgrading Reserved Nodes With the AWS CLI](https://docs.aws.amazon.com/redshift/latest/mgmt/purchase-reserved-node-offering-console.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [AcceptReservedNodeExchange](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/accept-reserved-node-exchange.html) in *AWS CLI Command Reference*.

## authorize-cluster-security-group-ingress

<a name="redshift_AuthorizeClusterSecurityGroupIngress_cli_topic"></a>

The following code example shows how to use authorize-cluster-security-group-ingress.

AWS CLI
Example 1: To authorize access to an EC2 security group
The following authorize-cluster-security-group-ingress example authorizes access to a named Amazon EC2 security group.

```
aws redshift authorize-cluster-security-group-ingress \
    --cluster-security-group-name {{mysecuritygroup}} \
    --ec2-security-group-name {{myec2securitygroup}} \
    --ec2-security-group-owner-id {{123456789012}}
```
Output:

```
{
    "ClusterSecurityGroup": {
        "ClusterSecurityGroupName": "mysecuritygroup",
        "Description": "This is my cluster security group",
        "EC2SecurityGroups": [
            {
                "Status": "authorizing",
                "EC2SecurityGroupName": "myec2securitygroup",
                "EC2SecurityGroupOwnerId": "123456789012",
                "Tags": []
            }
        ],
        "IPRanges": [],
        "Tags": []
    }
}
```
For more information, see [Infrastructure security in Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/security-network-isolation.html) in the *Amazon Redshift Management Guide*.
Example 2: To authorize access to a CIDR range
The following authorize-cluster-security-group-ingress example authorizes access to a CIDR range.

```
aws redshift authorize-cluster-security-group-ingress \
    --cluster-security-group-name {{mysecuritygroup}} \
    --cidrip {{192.168.100.100/32}}
```
Output:
