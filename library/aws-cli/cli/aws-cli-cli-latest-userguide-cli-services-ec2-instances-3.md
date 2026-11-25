---
title: "Launching, listing, and deleting Amazon EC2 instances in the AWS CLI: Add a block device to your instance"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-instances.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Launching, listing, and deleting Amazon EC2 instances in the AWS CLI: Add a block device to your instance."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-instances.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-instances-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-instances-4.md
---

# Launching, listing, and deleting Amazon EC2 instances in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-instances.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Launching, listing, and deleting Amazon EC2 instances in the AWS CLI: Add a block device to your instance.

## Add a block device to your instance

<a name="block-device-mapping"></a>

Each instance that you launch has an associated root device volume. You can use block device mapping to specify additional Amazon Elastic Block Store (Amazon EBS) volumes or instance store volumes to attach to an instance when it's launched.

To add a block device to your instance, specify the --block-device-mappings option when you use run-instances.

The following example parameter provisions a standard Amazon EBS volume that is 20 GB in size, and maps it to your instance using the identifier /dev/sdf.

```
--block-device-mappings "[{\"DeviceName\":\"{{/dev/sdf}}\",\"Ebs\":{\"VolumeSize\":{{20}},\"DeleteOnTermination\":false}}]"
```

The following example adds an Amazon EBS volume, mapped to /dev/sdf, based on an existing snapshot. A snapshot represents an image that is loaded onto the volume for you. When you specify a snapshot, you don't have to specify a volume size; it will be large enough to hold your image. However, if you do specify a size, it must be greater than or equal to the size of the snapshot.

```
--block-device-mappings "[{\"DeviceName\":\"{{/dev/sdf}}\",\"Ebs\":{\"SnapshotId\":\"{{snap-a1b2c3d4}}\"}}]"
```

The following example adds two volumes to your instance. The number of volumes available to your instance depends on its instance type.

```
--block-device-mappings "[{\"DeviceName\":\"{{/dev/sdf}}\",\"VirtualName\":\"{{ephemeral0}}\"},{\"DeviceName\":\"{{/dev/sdg}}\",\"VirtualName\":\"{{ephemeral1}}\"}]"
```

The following example creates the mapping (/dev/sdj), but doesn't provision a volume for the instance.

```
--block-device-mappings "[{\"DeviceName\":\"{{/dev/sdj}}\",\"NoDevice\":\"\"}]"
```

For more information, see [Block Device Mapping](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-device-mapping-concepts.html) in the *Amazon EC2 User Guide*.

## Add a tag to your instance

<a name="tagging-instances"></a>

A tag is a label that you assign to an AWS resource. It enables you to add metadata to your resources that you can use for a variety of purposes. For more information, see [Tagging Your Resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the *Amazon EC2 User Guide*.

The following example shows how to add a tag with the key name "Name" and the value "MyInstance" to the specified instance, by using the [aws ec2 create-tags](https://docs.aws.amazon.com/cli/latest/reference/ec2/create-tags.html) command.

```
$ aws ec2 create-tags --resources {{i-5203422c}} --tags Key={{Name}},Value={{MyInstance}}
```

## Connect to your instance

<a name="connecting-to-instances"></a>

When your instance is running, you can connect to it and use it just as you'd use a computer sitting in front of you. For more information, see [Connect to Your Amazon EC2 Instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/connect-to-linux-instance.html) in the *Amazon EC2 User Guide*.

## List your instances

<a name="listing-instances"></a>

You can use the AWS CLI to list your instances and view information about them. You can list all your instances, or filter the results based on the instances that you're interested in.

The following examples show how to use the [aws ec2 describe-instances](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-instances.html) command.

The following command lists all your instances.

```
$ aws ec2 describe-instances
```

The following command filters the list to only your t2.micro instances and outputs only the InstanceId values for each match.

```
$ aws ec2 describe-instances --filters "Name=instance-type,Values=t2.micro" --query "Reservations[].Instances[].InstanceId"
[
    "i-05e998023d9c69f9a"
]
```

The following command lists any of your instances that have the tag Name=MyInstance.

```
$ aws ec2 describe-instances --filters "Name=tag:{{Name}},Values={{MyInstance}}"
```

The following command lists your instances that were launched using any of the following AMIs: ami-x0123456, ami-y0123456, and ami-z0123456.

```
$ aws ec2 describe-instances --filters "Name=image-id,Values={{ami-x0123456}},{{ami-y0123456}},{{ami-z0123456}}"
```
