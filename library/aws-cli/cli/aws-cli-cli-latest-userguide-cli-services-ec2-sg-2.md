---
title: "Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI: Add rules to your security group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-sg.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI: Add rules to your security group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-sg.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-sg-3.md
---

# Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-sg.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Creating, configuring, and deleting Amazon EC2 security groups in the AWS CLI: Add rules to your security group.

## Add rules to your security group

<a name="configuring-a-security-group"></a>

When you run an Amazon EC2 instance, you must enable rules in the security group to allow incoming network traffic for your means of connecting to the image.

For example, if you're launching a Windows instance, you typically add a rule to allow inbound traffic on TCP port 3389 to support Remote Desktop Protocol (RDP). If you're launching a Linux instance, you typically add a rule to allow inbound traffic on TCP port 22 to support SSH connections.

Use the [aws ec2 authorize-security-group-ingress](https://docs.aws.amazon.com/cli/latest/reference/ec2/authorize-security-group-ingress.html) command to add a rule to your security group. A required parameter of this command is the public IP address of your computer, or the network (in the form of an address range) that your computer is attached to, in [CIDR](https://wikipedia.org/wiki/Classless_Inter-Domain_Routing) notation.

Note
We provide the following service, [https://checkip.global.api.aws/](https://checkip.global.api.aws/), to enable you to determine your public IP address. To find other services that can help you identify your IP address, use your browser to search for "*what is my IP address*". If you connect through an ISP or from behind your firewall using a dynamic IP address (through a NAT gateway from a private network), your address can change periodically. In that case, you must find out the range of IP addresses used by client computers.

The following example shows how to add a rule for RDP (TCP port 3389) to an EC2-VPC security group with the ID sg-903004f8 using your IP address.

To start, find your IP address.

```
$ curl https://checkip.amazonaws.com
{{x.x.x.x}}
```

You can then add the IP address to your security group by running the [aws ec2 authorize-security-group-ingress](https://docs.aws.amazon.com/cli/latest/reference/ec2/authorize-security-group-ingress.html) command.

## Add rules to your security group (cont. 1)

```
$ aws ec2 authorize-security-group-ingress --group-id {{sg-903004f8}} --protocol tcp --port 3389 --cidr {{x.x.x.x/x}}
```

The following command adds another rule to enable SSH to instances in the same security group.

```
$ aws ec2 authorize-security-group-ingress --group-id {{sg-903004f8}} --protocol tcp --port 22 --cidr {{x.x.x.x/x}}
```

To view the changes to the security group, run the [aws ec2 describe-security-groups](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-security-groups.html) command.

```
$ aws ec2 describe-security-groups --group-ids {{sg-903004f8}}
{
    "SecurityGroups": [
        {
            "IpPermissionsEgress": [
                {
                    "IpProtocol": "-1",
                    "IpRanges": [
                        {
                            "CidrIp": "0.0.0.0/0"
                        }
                    ],
                    "UserIdGroupPairs": []
                }
            ],
            "Description": "My security group"
            "IpPermissions": [
                {
                    "ToPort": 22,
                    "IpProtocol": "tcp",
                    "IpRanges": [
                        {
                            "CidrIp": "{{x.x.x.x/x}}"
                        }
                    ]
                    "UserIdGroupPairs": [],
                    "FromPort": 22
                }
            ],
            "GroupName": "my-sg",
            "OwnerId": "123456789012",
            "GroupId": "sg-903004f8"
        }
    ]
}
```

## Delete your security group

<a name="deleting-a-security-group"></a>

To delete a security group, run the [aws ec2 delete-security-group](https://docs.aws.amazon.com/cli/latest/reference/ec2/delete-security-group.html) command.

Note
You can't delete a security group if it's currently attached to an environment.

The following command example deletes an EC2-VPC security group.

```
$ aws ec2 delete-security-group --group-id {{sg-903004f8}}
```
