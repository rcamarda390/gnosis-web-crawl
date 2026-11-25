---
title: "Amazon EC2 examples using AWS CLI: modify-launch-template"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-launch-template."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-270.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-272.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-launch-template.

## modify-launch-template

<a name="ec2_ModifyLaunchTemplate_cli_topic"></a>

The following code example shows how to use modify-launch-template.

AWS CLI
To change the default launch template version
The following modify-launch-template example specifies version 2 of the specified launch template as the default version.

```
aws ec2 modify-launch-template \
    --launch-template-id {{lt-0abcd2907511931ef}} \
    --default-version {{2}}
```
Output:

```
{
    "LaunchTemplate": {
        "LatestVersionNumber": 2,
        "LaunchTemplateId": "lt-0abcd2907511931ef",
        "LaunchTemplateName": "WebServers",
        "DefaultVersionNumber": 2,
        "CreatedBy": "arn:aws:iam::123456789012:root",
        "CreateTime": "2017-12-01T13:35:46.000Z"
    }
}
```
For more information, see [Modify a launch template (manage launch template versions)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-launch-template-versions.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyLaunchTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-launch-template.html) in *AWS CLI Command Reference*.

## modify-managed-prefix-list

<a name="ec2_ModifyManagedPrefixList_cli_topic"></a>

The following code example shows how to use modify-managed-prefix-list.

AWS CLI
To modify a prefix list
The following modify-managed-prefix-list example adds an entry to the specified prefix list.

```
aws ec2 modify-managed-prefix-list \
    --prefix-list-id {{pl-0123456abcabcabc1}} \
    --add-entries {{Cidr=10.1.0.0/16,Description=vpc-c}} \
    --current-version {{1}}
```
Output:

```
{
    "PrefixList": {
        "PrefixListId": "pl-0123456abcabcabc1",
        "AddressFamily": "IPv4",
        "State": "modify-in-progress",
        "PrefixListArn": "arn:aws:ec2:us-west-2:123456789012:prefix-list/pl-0123456abcabcabc1",
        "PrefixListName": "vpc-cidrs",
        "MaxEntries": 10,
        "Version": 1,
        "OwnerId": "123456789012"
    }
}
```
For more information, see [Managed prefix lists](https://docs.aws.amazon.com/vpc/latest/userguide/managed-prefix-lists.html) in the *Amazon VPC User Guide*.
+  For API details, see [ModifyManagedPrefixList](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-managed-prefix-list.html) in *AWS CLI Command Reference*.

## modify-network-interface-attribute

<a name="ec2_ModifyNetworkInterfaceAttribute_cli_topic"></a>

The following code example shows how to use modify-network-interface-attribute.

AWS CLI
Example 1: To modify the attachment attribute of a network interface
The following modify-network-interface-attribute example modifies the attachment attribute of the specified network interface.

```
aws ec2 modify-network-interface-attribute \
    --network-interface-id {{eni-686ea200}} \
    --attachment {{AttachmentId=eni-attach-43348162,DeleteOnTermination=false}}
```
This command produces no output.
Example 2: To modify the description attribute of a network interface
The following modify-network-interface-attribute example modifies the description attribute of the specified network interface.

```
aws ec2 modify-network-interface-attribute \
    --network-interface-id {{eni-686ea200}} \
    --description {{"My description"}}
```
This command produces no output.
Example 3: To modify the groupSet attribute of a network interface
The following modify-network-interface-attribute example modifies the groupSet attribute of the specified network interface.

```
aws ec2 modify-network-interface-attribute \
    --network-interface-id {{eni-686ea200}} \
    --groups {{sg-903004f8}} {{sg-1a2b3c4d}}
```
This command produces no output.
Example 4: To modify the sourceDestCheck attribute of a network interface
The following modify-network-interface-attribute example modifies the sourceDestCheck attribute of the specified network interface.
