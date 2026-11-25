---
title: "Amazon EC2 examples using AWS CLI: delete-ipam-scope"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-ipam-scope."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-81.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-83.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-ipam-scope.

## delete-ipam-scope

<a name="ec2_DeleteIpamScope_cli_topic"></a>

The following code example shows how to use delete-ipam-scope.

AWS CLI
To delete an IPAM scope
The following delete-ipam-scope example deletes an IPAM.

```
aws ec2 delete-ipam-scope \
    --ipam-scope-id {{ipam-scope-01c1ebab2b63bd7e4}}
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
        "State": "delete-in-progress"
    }
}
```
For more information, see [Delete a scope](https://docs.aws.amazon.com/vpc/latest/ipam/delete-scope-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [DeleteIpamScope](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-ipam-scope.html) in *AWS CLI Command Reference*.

## delete-ipam

<a name="ec2_DeleteIpam_cli_topic"></a>

The following code example shows how to use delete-ipam.

AWS CLI
To delete an IPAM
The following delete-ipam example deletes an IPAM.

```
aws ec2 delete-ipam \
    --ipam-id {{ipam-036486dfa6af58ee0}}
```
Output:

```
{
    "Ipam": {
        "OwnerId": "123456789012",
        "IpamId": "ipam-036486dfa6af58ee0",
        "IpamArn": "arn:aws:ec2::123456789012:ipam/ipam-036486dfa6af58ee0",
        "IpamRegion": "us-west-2",
        "PublicDefaultScopeId": "ipam-scope-071b8042b0195c183",
        "PrivateDefaultScopeId": "ipam-scope-0807405dece705a30",
        "ScopeCount": 2,
        "OperatingRegions": [
            {
                "RegionName": "us-west-2"
            }
        ],
        "State": "delete-in-progress"
    }
}
```
For more information, see [Delete an IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/delete-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [DeleteIpam](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-ipam.html) in *AWS CLI Command Reference*.

## delete-key-pair

<a name="ec2_DeleteKeyPair_cli_topic"></a>

The following code example shows how to use delete-key-pair.

AWS CLI
To delete a key pair
The following delete-key-pair example deletes the specified key pair.

```
aws ec2 delete-key-pair \
    --key-name {{my-key-pair}}
```
Output:

```
{
    "Return": true,
    "KeyPairId": "key-03c8d3aceb53b507"
}
```
For more information, see [Create and delete key pairs](https://docs.aws.amazon.com/cli/latest/userguide/cli-ec2-keypairs.html) in the *AWS Command Line Interface User Guide*.
+  For API details, see [DeleteKeyPair](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-key-pair.html) in *AWS CLI Command Reference*.

## delete-launch-template-versions

<a name="ec2_DeleteLaunchTemplateVersions_cli_topic"></a>

The following code example shows how to use delete-launch-template-versions.

AWS CLI
To delete a launch template version
The following delete-launch-template-versions example deletes the specified launch template version.

```
aws ec2 delete-launch-template-versions \
    --launch-template-id {{lt-0abcd1234567890ab}} \
    --versions {{1}}
```
Output:

```
{
    "UnsuccessfullyDeletedLaunchTemplateVersions": [],
    "SuccessfullyDeletedLaunchTemplateVersions": [
        {
            "LaunchTemplateName": "TestVersion",
            "VersionNumber": 1,
            "LaunchTemplateId": "lt-0abcd1234567890ab"
        }
    ]
}
```
For more information, see [Delete a launch template or a launch template version](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/delete-launch-template.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DeleteLaunchTemplateVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-launch-template-versions.html) in *AWS CLI Command Reference*.
