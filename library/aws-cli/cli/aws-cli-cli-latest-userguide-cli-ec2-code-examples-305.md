---
title: "Amazon EC2 examples using AWS CLI: restore-snapshot-tier (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: restore-snapshot-tier (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-304.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-306.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: restore-snapshot-tier (cont. 1).

## restore-snapshot-tier (cont. 1)

```
{
    "SnapshotId": "snap-01234567890abcedf",
    "RestoreDuration": 10,
    "IsPermanentRestore": false
}
```
For more information about snapshot archiving, see [Archive Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-archive.html) in the *Amazon EBS User Guide*.
Example 4: To modify the restore type
The following restore-snapshot-tier example changes the restore type for the specified snapshot from temporary to permanent.

```
aws ec2 restore-snapshot-tier \
    --snapshot-id {{snap-01234567890abcedf}} \
    --permanent-restore
```
Output:

```
{
    "SnapshotId": "snap-01234567890abcedf",
    "IsPermanentRestore": true
}
```
For more information about snapshot archiving, see [Archive Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/snapshot-archive.html) in the *Amazon EBS User Guide*.
+  For API details, see [RestoreSnapshotTier](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/restore-snapshot-tier.html) in *AWS CLI Command Reference*.

## revoke-client-vpn-ingress

<a name="ec2_RevokeClientVpnIngress_cli_topic"></a>

The following code example shows how to use revoke-client-vpn-ingress.

AWS CLI
To revoke an authorization rule for a Client VPN endpoint
The following revoke-client-vpn-ingress example revokes a rule for internet access (0.0.0.0/0) for all groups.

```
aws ec2 revoke-client-vpn-ingress \
    --client-vpn-endpoint-id {{cvpn-endpoint-123456789abcabcde}} \
    --target-network-cidr {{0.0.0.0/0}} \
    --revoke-all-groups
```
Output:

```
{
    "Status": {
        "Code": "revoking"
    }
}
```
For more information, see [Authorization Rules](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-rules.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [RevokeClientVpnIngress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/revoke-client-vpn-ingress.html) in *AWS CLI Command Reference*.

## revoke-security-group-egress

<a name="ec2_RevokeSecurityGroupEgress_cli_topic"></a>

The following code example shows how to use revoke-security-group-egress.

AWS CLI
Example 1: To remove the rule that allows outbound traffic to a specific address range
The following revoke-security-group-egress example command removes the rule that grants access to the specified address ranges on TCP port 80.

```
aws ec2 revoke-security-group-egress \
    --group-id {{sg-026c12253ce15eff7}} \
    --ip-permissions '{{IpProtocol=tcp,FromPort=80,ToPort=80,IpRanges=[{CidrIp=10.0.0.0/16}]}}'
```
This command produces no output.
For more information, see [Security groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html) in the *Amazon EC2 User Guide*.
Example 2: To remove the rule that allows outbound traffic to a specific security group
The following revoke-security-group-egress example command removes the rule that grants access to the specified security group on TCP port 80.

```
aws ec2 revoke-security-group-egress \
    --group-id {{sg-026c12253ce15eff7}} \
    --ip-permissions '{{[{"IpProtocol": "tcp", "FromPort": 443, "ToPort": 443,"UserIdGroupPairs": [{"GroupId": "sg-06df23a01ff2df86d"}]}]}}'
```
This command produces no output.
For more information, see [Security groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html) in the *Amazon EC2 User Guide*.
+  For API details, see [RevokeSecurityGroupEgress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/revoke-security-group-egress.html) in *AWS CLI Command Reference*.
