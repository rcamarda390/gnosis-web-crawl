---
title: "Amazon EC2 examples using AWS CLI: delete-route"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-route."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-87.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-89.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-route.

## delete-route

<a name="ec2_DeleteRoute_cli_topic"></a>

The following code example shows how to use delete-route.

AWS CLI
To delete a route
The following delete-route example deletes the specified route from the specified route table.

```
aws ec2 delete-route \
    --route-table-id {{rtb-22574640}} \
    --destination-cidr-block {{0.0.0.0/0}}
```
This command produces no output.
For more information, see [Add, modify, and remove routes](https://docs.aws.amazon.com/vpc/latest/userguide/WorkWithRouteTables.html#AddRemoveRoutes) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteRoute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-route.html) in *AWS CLI Command Reference*.

## delete-security-group

<a name="ec2_DeleteSecurityGroup_cli_topic"></a>

The following code example shows how to use delete-security-group.

AWS CLI
Example 1: To delete a security group (EC2-Classic)
The following delete-security-group example deletes the security group named MySecurityGroup.

```
aws ec2 delete-security-group \
    --group-name {{MySecurityGroup}}
```
Output:

```
{
    "Return": true,
    "GroupId": "sg-1a2b3c4d"
}
```
For more information, see [Delete an Amazon EC2 security group](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/deleting-security-group.html) in the *Amazon EC2 User Guide*.
Example 2: To delete a security group (EC2-VPC)
The following delete-security-group example deletes the security group with the ID sg-903004f8. Note that you can't reference a security group for EC2-VPC by name.

```
aws ec2 delete-security-group \
    --group-id {{sg-903004f8}}
```
Output:

```
{
    "Return": true,
    "GroupId": "sg-903004f8"
}
```
For more information, see [Delete an Amazon EC2 security group](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/deleting-security-group.html) in the *Amazon EC2 User Guide* and [Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-sg.md) in the *AWS CLI User Guide*.
+  For API details, see [DeleteSecurityGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-security-group.html) in *AWS CLI Command Reference*.

## delete-snapshot

<a name="ec2_DeleteSnapshot_cli_topic"></a>

The following code example shows how to use delete-snapshot.

AWS CLI
To delete a snapshot
The following delete-snapshot example deletes a snapshot with the snapshot ID of snap-1234567890abcdef0.

```
aws ec2 delete-snapshot \
    --snapshot-id {{snap-1234567890abcdef0}}
```
This command produces no output.
For more information, see [Delete an Amazon EBS snapshot](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-deleting-snapshot.html) in the *Amazon EBS User Guide*.
+  For API details, see [DeleteSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-snapshot.html) in *AWS CLI Command Reference*.

## delete-spot-datafeed-subscription

<a name="ec2_DeleteSpotDatafeedSubscription_cli_topic"></a>

The following code example shows how to use delete-spot-datafeed-subscription.

AWS CLI
To cancel a Spot Instance data feed subscription
The following delete-spot-datafeed-subscription example deletes a Spot data feed subscription for the account.

```
aws ec2 delete-spot-datafeed-subscription
```
This command produces no output.
For more information, see [Track your Spot Instance costs using the Spot Instance data feed](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-data-feeds.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DeleteSpotDatafeedSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-spot-datafeed-subscription.html) in *AWS CLI Command Reference*.
