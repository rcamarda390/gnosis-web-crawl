---
title: "Amazon EC2 examples using AWS CLI: release-ipam-pool-allocation (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: release-ipam-pool-allocation (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-294.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-296.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: release-ipam-pool-allocation (cont. 1).

## release-ipam-pool-allocation (cont. 1)

```
{
    "Success": true
}
```
Once you release an allocation, you may want to run [delete-ipam-pool](https://docs.aws.amazon.com/cli/latest/reference/ec2/delete-ipam-pool.html).
+  For API details, see [ReleaseIpamPoolAllocation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/release-ipam-pool-allocation.html) in *AWS CLI Command Reference*.

## replace-iam-instance-profile-association

<a name="ec2_ReplaceIamInstanceProfileAssociation_cli_topic"></a>

The following code example shows how to use replace-iam-instance-profile-association.

AWS CLI
To replace an IAM instance profile for an instance
The following replace-iam-instance-profile-association example replaces the IAM instance profile represented by the association iip-assoc-060bae234aac2e7fa with the IAM instance profile named AdminRole.

```
aws ec2 replace-iam-instance-profile-association \
    --iam-instance-profile {{Name=AdminRole}} \
    --association-id {{iip-assoc-060bae234aac2e7fa}}
```
Output:

```
{
    "IamInstanceProfileAssociation": {
        "InstanceId": "i-087711ddaf98f9489",
        "State": "associating",
        "AssociationId": "iip-assoc-0b215292fab192820",
        "IamInstanceProfile": {
            "Id": "AIPAJLNLDX3AMYZNWYYAY",
            "Arn": "arn:aws:iam::123456789012:instance-profile/AdminRole"
        }
    }
}
```
For more information, see [IAM roles for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ReplaceIamInstanceProfileAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/replace-iam-instance-profile-association.html) in *AWS CLI Command Reference*.

## replace-network-acl-association

<a name="ec2_ReplaceNetworkAclAssociation_cli_topic"></a>

The following code example shows how to use replace-network-acl-association.

AWS CLI
To replace the network ACL associated with a subnet
The following replace-network-acl-association example associates the specified network ACL with the subnet for the specified network ACL association.

```
aws ec2 replace-network-acl-association \
    --association-id {{aclassoc-e5b95c8c}} \
    --network-acl-id {{acl-5fb85d36}}
```
Output:

```
{
    "NewAssociationId": "aclassoc-3999875b"
}
```
For more information, see [Control subnet traffic with network access control lists](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html) in the *Amazon VPC User Guide*.
+  For API details, see [ReplaceNetworkAclAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/replace-network-acl-association.html) in *AWS CLI Command Reference*.

## replace-network-acl-entry

<a name="ec2_ReplaceNetworkAclEntry_cli_topic"></a>

The following code example shows how to use replace-network-acl-entry.

AWS CLI
To replace a network ACL entry
The following replace-network-acl-entry example replaces an entry for the specified network ACL. The new rule 100 allows ingress traffic from 203.0.113.12/24 on UDP port 53 (DNS) into any associated subnet.

```
aws ec2 replace-network-acl-entry \
    --network-acl-id {{acl-5fb85d36}} \
    --ingress \
    --rule-number {{100}} \
    --protocol {{udp}} \
    --port-range {{From=53,To=53}} \
    --cidr-block {{203.0.113.12/24}} \
    --rule-action {{allow}}
```
This command produces no output.
For more information, see [Network ACL rules](https://docs.aws.amazon.com/vpc/latest/userguide/nacl-rules.html) in the *Amazon VPC User Guide*.
+  For API details, see [ReplaceNetworkAclEntry](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/replace-network-acl-entry.html) in *AWS CLI Command Reference*.
