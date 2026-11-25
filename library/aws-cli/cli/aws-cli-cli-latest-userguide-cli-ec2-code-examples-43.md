---
title: "Amazon EC2 examples using AWS CLI: create-network-acl-entry"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-network-acl-entry."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-42.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-44.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-network-acl-entry.

## create-network-acl-entry

<a name="ec2_CreateNetworkAclEntry_cli_topic"></a>

The following code example shows how to use create-network-acl-entry.

AWS CLI
To create a network ACL entry
The following create-network-acl-entry example creates an entry for the specified network ACL. The rule allows ingress traffic from any IPv4 address (0.0.0.0/0) on UDP port 53 (DNS) into any associated subnet.

```
aws ec2 create-network-acl-entry \
    --network-acl-id {{acl-5fb85d36}} \
    --ingress \
    --rule-number {{100}} \
    --protocol {{udp}} \
    --port-range {{From=53,To=53}} \
    --cidr-block {{0.0.0.0/0}} \
    --rule-action {{allow}}
```
This command produces no output.
For more information, see [Network ACL rules](https://docs.aws.amazon.com/vpc/latest/userguide/nacl-rules.html) in the *Amazon VPC User Guide*.
The following create-network-acl-entry example creates a rule for the specified network ACL that allows ingress traffic from any IPv6 address (::/0) on TCP port 80 (HTTP).

```
aws ec2 create-network-acl-entry \
    --network-acl-id {{acl-5fb85d36}} \
    --ingress \
    --rule-number {{120}} \
    --protocol {{tcp}} \
    --port-range {{From=80,To=80}} \
    --ipv6-cidr-block {{::/0}} \
    --rule-action {{allow}}
```
This command produces no output.
For more information, see [Network ACL rules](https://docs.aws.amazon.com/vpc/latest/userguide/nacl-rules.html) in the *Amazon VPC User Guide*.
+  For API details, see [CreateNetworkAclEntry](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-network-acl-entry.html) in *AWS CLI Command Reference*.

## create-network-acl

<a name="ec2_CreateNetworkAcl_cli_topic"></a>

The following code example shows how to use create-network-acl.

AWS CLI
To create a network ACL
The following create-network-acl example creates a network ACL for the specified VPC.

```
aws ec2 create-network-acl \
    --vpc-id {{vpc-a01106c2}}
```
Output:

```
{
    "NetworkAcl": {
        "Associations": [],
        "NetworkAclId": "acl-5fb85d36",
        "VpcId": "vpc-a01106c2",
        "Tags": [],
        "Entries": [
            {
                "CidrBlock": "0.0.0.0/0",
                "RuleNumber": 32767,
                "Protocol": "-1",
                "Egress": true,
                "RuleAction": "deny"
            },
            {
                "CidrBlock": "0.0.0.0/0",
                "RuleNumber": 32767,
                "Protocol": "-1",
                "Egress": false,
                "RuleAction": "deny"
            }
        ],
        "IsDefault": false
    }
}
```
For more information, see [Create a network ACL for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/create-network-acl.html) in the *Amazon VPC User Guide*.
+  For API details, see [CreateNetworkAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-network-acl.html) in *AWS CLI Command Reference*.

## create-network-insights-access-scope

<a name="ec2_CreateNetworkInsightsAccessScope_cli_topic"></a>

The following code example shows how to use create-network-insights-access-scope.

AWS CLI
To create a Network Access Scope
The following create-network-insights-access-scope example creates a Network Access Scope.

```
aws ec2 create-network-insights-access-scope \
    --cli-input-json {{file://access-scope-file.json}}
```
Contents of access-scope-file.json:

```
{
    "MatchPaths": [
        {
            "Source": {
                "ResourceStatement": {
                    "Resources": [
                        "vpc-abcd12e3"
                    ]
                }
            }
        }
    ],
    "ExcludePaths": [
        {
            "Source": {
                "ResourceStatement": {
                    "ResourceTypes": [
                        "AWS::EC2::InternetGateway"
                    ]
                }
            }
        }
    ]
}
```
Output:
