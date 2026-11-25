---
title: "Amazon EC2 examples using AWS CLI: unassign-private-nat-gateway-address"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: unassign-private-nat-gateway-address."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-322.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-324.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: unassign-private-nat-gateway-address.

## unassign-private-nat-gateway-address

<a name="ec2_UnassignPrivateNatGatewayAddress_cli_topic"></a>

The following code example shows how to use unassign-private-nat-gateway-address.

AWS CLI
To unassign a private IP address from your private NAT gateway
The following unassign-private-nat-gateway-address example unassigns the specified IP address from the specified private NAT gateway.

```
aws ec2 unassign-private-nat-gateway-address \
    --nat-gateway-id {{nat-1234567890abcdef0}} \
    --private-ip-addresses {{10.0.20.197}}
```
Output:

```
{
    "NatGatewayId": "nat-0ee3edd182361f662",
    "NatGatewayAddresses": [
        {
            "NetworkInterfaceId": "eni-0065a61b324d1897a",
            "PrivateIp": "10.0.20.197",
            "IsPrimary": false,
            "Status": "unassigning"
        }
    ]
}
```
For more information, see [NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html) in the *Amazon VPC User Guide*.
+  For API details, see [UnassignPrivateNatGatewayAddress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/unassign-private-nat-gateway-address.html) in *AWS CLI Command Reference*.

## unlock-snapshot

<a name="ec2_UnlockSnapshot_cli_topic"></a>

The following code example shows how to use unlock-snapshot.

AWS CLI
To unlock a snapshot
The following unlock-snapshot example unlocks the specified snapshot.

```
aws ec2 unlock-snapshot \
    --snapshot-id {{snap-0b5e733b4a8df6e0d}}
```
Output:

```
{
    "SnapshotId": "snap-0b5e733b4a8df6e0d"
}
```
For more information, see [Snapshot lock](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshot-lock.html) in the *Amazon EBS User Guide*.
+  For API details, see [UnlockSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/unlock-snapshot.html) in *AWS CLI Command Reference*.

## unmonitor-instances

<a name="ec2_UnmonitorInstances_cli_topic"></a>

The following code example shows how to use unmonitor-instances.

AWS CLI
To disable detailed monitoring for an instance
The following unmonitor-instances example disables detailed monitoring for the specified instance.

```
aws ec2 unmonitor-instances \
    --instance-ids {{i-1234567890abcdef0}}
```
Output:

```
{
    "InstanceMonitorings": [
        {
            "InstanceId": "i-1234567890abcdef0",
            "Monitoring": {
                "State": "disabling"
            }
        }
    ]
}
```
For more information, see [Manage detailed monitoring for your EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-detailed-monitoring.html) in the *Amazon EC2 User Guide*.
+  For API details, see [UnmonitorInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/unmonitor-instances.html) in *AWS CLI Command Reference*.

## update-security-group-rule-descriptions-egress

<a name="ec2_UpdateSecurityGroupRuleDescriptionsEgress_cli_topic"></a>

The following code example shows how to use update-security-group-rule-descriptions-egress.

AWS CLI
To update the description of an outbound security group rule
The following update-security-group-rule-descriptions-egress example updates the description for the security group rule for the specified port and IPv4 address range. The description 'Outbound HTTP access to server 2' replaces any existing description for the rule.

```
aws ec2 update-security-group-rule-descriptions-egress \
    --group-id {{sg-02f0d35a850ba727f}} \
    --ip-permissions IpProtocol=tcp,FromPort=80,ToPort=80,IpRanges=[{CidrIp=203.0.113.0/24,Description="Outbound HTTP access to server 2"}]
```
Output:

```
{
    "Return": true
}
```
For more information, see [Security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html) in the *Amazon EC2 User Guide*.
+  For API details, see [UpdateSecurityGroupRuleDescriptionsEgress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/update-security-group-rule-descriptions-egress.html) in *AWS CLI Command Reference*.
