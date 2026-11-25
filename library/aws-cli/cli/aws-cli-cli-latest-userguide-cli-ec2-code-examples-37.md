---
title: "Amazon EC2 examples using AWS CLI: create-ipam-scope"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-ipam-scope."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-36.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-38.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-ipam-scope.

## create-ipam-scope

<a name="ec2_CreateIpamScope_cli_topic"></a>

The following code example shows how to use create-ipam-scope.

AWS CLI
To create an IPAM scope
The following create-ipam-scope example creates an IPAM scope.
For Linux, use the following command.

```
aws ec2 create-ipam-scope \
    --ipam-id {{ipam-08440e7a3acde3908}} \
    --description {{"Example description"}} \
    --tag-specifications '{{ResourceType=ipam-scope,Tags=[{Key=Name,Value="Example name value"}]}}'
```
For Windows, use the following command.

```
aws ec2 create-ipam-scope {{^}}
    --ipam-id {{ipam-08440e7a3acde3908}} {{^}}
    --description {{"Example description"}} {{^}}
    --tag-specifications ResourceType=ipam-scope,Tags=[{Key=Name,Value="Example name value"}]
```
Output:

```
{
    "IpamScope": {
        "OwnerId": "123456789012",
        "IpamScopeId": "ipam-scope-01c1ebab2b63bd7e4",
        "IpamScopeArn": "arn:aws:ec2::123456789012:ipam-scope/ipam-scope-01c1ebab2b63bd7e4",
        "IpamArn": "arn:aws:ec2::123456789012:ipam/ipam-08440e7a3acde3908",
        "IpamRegion": "us-west-2",
        "IpamScopeType": "private",
        "IsDefault": false,
        "Description": "Example description",
        "PoolCount": 0,
        "State": "create-in-progress",
        "Tags": [
            {
                "Key": "Name",
                "Value": "Example name value"
            }
        ]
    }
}
```
For more information, see [Create additional scopes](https://docs.aws.amazon.com/vpc/latest/ipam/add-scope-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [CreateIpamScope](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-ipam-scope.html) in *AWS CLI Command Reference*.

## create-ipam

<a name="ec2_CreateIpam_cli_topic"></a>

The following code example shows how to use create-ipam.

AWS CLI
To create an IPAM
The following create-ipam example creates an IPAM.
For Linux, use the following command.

```
aws ec2 create-ipam \
    --description {{"Example description"}} \
    --operating-regions {{"RegionName=us-east-2"}} {{"RegionName=us-west-1"}} \
    --tag-specifications '{{ResourceType=ipam,Tags=[{Key=Name,Value=ExampleIPAM}]}}'
```
For Windows, use the following command.

```
aws ec2 create-ipam {{^}}
    --description {{"Example description"}} {{^}}
    --operating-regions {{"RegionName=us-east-2"}} {{"RegionName=us-west-1"}} {{^}}
    --tag-specifications {{ResourceType=ipam,Tags=[{Key=Name,Value=ExampleIPAM}]}}
```
Output:

```
{
    "Ipam": {
        "OwnerId": "123456789012",
        "IpamId": "ipam-036486dfa6af58ee0",
        "IpamArn": "arn:aws:ec2::123456789012:ipam/ipam-036486dfa6af58ee0",
        "IpamRegion": "us-east-1",
        "PublicDefaultScopeId": "ipam-scope-071b8042b0195c183",
        "PrivateDefaultScopeId": "ipam-scope-0807405dece705a30",
        "ScopeCount": 2,
        "OperatingRegions": [
            {
                "RegionName": "us-east-2"
            },
            {
                "RegionName": "us-west-1"
            },
            {
                "RegionName": "us-east-1"
            }
        ],
        "State": "create-in-progress",
        "Tags": [
            {
                "Key": "Name",
                "Value": "ExampleIPAM"
            }
        ]
    }
}
```
For more information, see [Create an IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/create-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [CreateIpam](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-ipam.html) in *AWS CLI Command Reference*.
