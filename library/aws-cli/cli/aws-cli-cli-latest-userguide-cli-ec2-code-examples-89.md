---
title: "Amazon EC2 examples using AWS CLI: delete-subnet-cidr-reservation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-subnet-cidr-reservation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-88.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-90.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-subnet-cidr-reservation.

## delete-subnet-cidr-reservation

<a name="ec2_DeleteSubnetCidrReservation_cli_topic"></a>

The following code example shows how to use delete-subnet-cidr-reservation.

AWS CLI
To delete a subnet CIDR reservation
The following delete-subnet-cidr-reservation example deletes the specified subnet CIDR reservation.

```
aws ec2 delete-subnet-cidr-reservation \
    --subnet-cidr-reservation-id {{scr-044f977c4eEXAMPLE}}
```
Output:

```
{
    "DeletedSubnetCidrReservation": {
        "SubnetCidrReservationId": "scr-044f977c4eEXAMPLE",
        "SubnetId": "subnet-03c51e2e6cEXAMPLE",
        "Cidr": "10.1.0.16/28",
        "ReservationType": "prefix",
        "OwnerId": "123456789012"
    }
}
```
For more information, see [Subnet CIDR reservations](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-cidr-reservation.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteSubnetCidrReservation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-subnet-cidr-reservation.html) in *AWS CLI Command Reference*.

## delete-subnet

<a name="ec2_DeleteSubnet_cli_topic"></a>

The following code example shows how to use delete-subnet.

AWS CLI
To delete a subnet
The following delete-subnet example deletes the specified subnet.

```
aws ec2 delete-subnet \
    --subnet-id {{subnet-9d4a7b6c}}
```
This command produces no output.
For more information, see [Delete a subnet](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-deleting.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteSubnet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-subnet.html) in *AWS CLI Command Reference*.

## delete-tags

<a name="ec2_DeleteTags_cli_topic"></a>

The following code example shows how to use delete-tags.

AWS CLI
Example 1: To delete a tag from a resource
The following delete-tags example deletes the tag Stack=Test from the specified image. When you specify both a value and a key name, the tag is deleted only if the tag's value matches the specified value.

```
aws ec2 delete-tags \
    --resources {{ami-1234567890abcdef0}} \
    --tags {{Key=Stack,Value=Test}}
```
This command produces no output.
It's optional to specify the value for a tag. The following delete-tags example deletes the tag with the key name purpose from the specified instance, regardless of the tag value for the tag.

```
aws ec2 delete-tags \
    --resources {{i-1234567890abcdef0}} \
    --tags {{Key=purpose}}
```
This command produces no output.
If you specify the empty string as the tag value, the tag is deleted only if the tag's value is the empty string. The following delete-tags example specifies the empty string as the tag value for the tag to delete.

```
aws ec2 delete-tags \
    --resources {{i-1234567890abcdef0}} \
    --tags {{Key=Name,Value=}}
```
This command produces no output.
For more information, see [Tag your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the *Amazon EC2 User Guide*.
Example 2: To delete a tag from multiple resources
The following delete-tags example deletes the tagPurpose=Test from both an instance and an AMI. As shown in the previous example, you can omit the tag value from the command.

## delete-tags (cont. 1)

```
aws ec2 delete-tags \
    --resources {{i-1234567890abcdef0}} {{ami-1234567890abcdef0}} \
    --tags {{Key=Purpose}}
```
This command produces no output.
For more information, see [Tag your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DeleteTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-tags.html) in *AWS CLI Command Reference*.
