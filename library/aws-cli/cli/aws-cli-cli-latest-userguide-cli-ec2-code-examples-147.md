---
title: "Amazon EC2 examples using AWS CLI: describe-instances (cont. 14)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-instances (cont. 14)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-146.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-148.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-instances (cont. 14).

## describe-instances (cont. 14)

Example 8: To display only instance and subnet IDs for all instances
The following describe-instances examples use the --query parameter to display only the instance and subnet IDs for all instances, in JSON format.
For Linux and macOS, use the following command.

```
aws ec2 describe-instances \
    --query '{{Reservations[*].Instances[*].{Instance:InstanceId,Subnet:SubnetId}}}'
```
For Windows, use the following command.

```
aws ec2 describe-instances {{^}}
    --query {{"Reservations[*].Instances[*].{Instance:InstanceId,Subnet:SubnetId}"}}
```
Output:

```
[
    {
        "Instance": "i-057750d42936e468a",
        "Subnet": "subnet-069beee9b12030077"
    },
    {
        "Instance": "i-001efd250faaa6ffa",
        "Subnet": "subnet-0b715c6b7db68927a"
    },
    {
        "Instance": "i-027552a73f021f3bd",
        "Subnet": "subnet-0250c25a1f4e15235"
    }
]
```
Example 9: To filter instances of the specified type and only display their instance IDs
The following describe-instances example uses filters to scope the results to instances of the specified type and the --query parameter to display only the instance IDs.

```
aws ec2 describe-instances \
    --filters {{"Name=instance-type,Values=t2.micro"}} \
    --query {{"Reservations[*].Instances[*].[InstanceId]"}} \
    --output {{text}}
```
Output:

```
i-031c0dc19de2fb70c
i-00d8bff789a736b75
i-0b715c6b7db68927a
i-0626d4edd54f1286d
i-00b8ae04f9f99908e
i-0fc71c25d2374130c
```
Example 10: To filter instances of the specified type and only display their instance IDs, Availability Zone, and the specified tag value
The following describe-instances examples display the instance ID, Availability Zone, and the value of the Name tag for instances that have a tag with the name tag-key, in table format.
For Linux and macOS, use the following command.

## describe-instances (cont. 15)

```
aws ec2 describe-instances \
    --filters {{Name=tag-key,Values=Name}} \
    --query '{{Reservations[*].Instances[*].{Instance:InstanceId,AZ:Placement.AvailabilityZone,Name:Tags[?Key==`"Name"`]|[0].Value}}}' \
    --output {{table}}
```
For Windows, use the following command.

```
aws ec2 describe-instances {{^}}
    --filters {{Name=tag-key,Values=Name}} {{^}}
    --query {{"Reservations[*].Instances[*].{Instance:InstanceId,AZ:Placement.AvailabilityZone,Name:Tags[?Key=='Name']|[0].Value}"}} {{^}}
    --output {{table}}
```
Output:

```
-------------------------------------------------------------
|                     DescribeInstances                     |
+--------------+-----------------------+--------------------+
|      AZ      |       Instance        |        Name        |
+--------------+-----------------------+--------------------+
|  us-west-2b  |  i-057750d42936e468a  |  my-prod-server    |
|  us-west-2a  |  i-001efd250faaa6ffa  |  test-server-1     |
|  us-west-2a  |  i-027552a73f021f3bd  |  test-server-2     |
+--------------+-----------------------+--------------------+
```
Example 11: To describe instances in a partition placement group
The following describe-instances example describes the specified instance. The output includes the placement information for the instance, which contains the placement group name and the partition number for the instance.

```
aws ec2 describe-instances \
    --instance-ids {{i-0123a4567abcd1234}} \
    --query {{"Reservations[*].Instances[*].Placement"}}
```
Output:
