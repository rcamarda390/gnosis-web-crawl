---
title: "Amazon EC2 examples using AWS CLI: delete-managed-prefix-list"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-managed-prefix-list."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-84.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-86.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-managed-prefix-list.

## delete-managed-prefix-list

<a name="ec2_DeleteManagedPrefixList_cli_topic"></a>

The following code example shows how to use delete-managed-prefix-list.

AWS CLI
To delete a prefix list
The following delete-managed-prefix-list example deletes the specified prefix list.

```
aws ec2 delete-managed-prefix-list \
    --prefix-list-id {{pl-0123456abcabcabc1}}
```
Output:

```
{
    "PrefixList": {
        "PrefixListId": "pl-0123456abcabcabc1",
        "AddressFamily": "IPv4",
        "State": "delete-in-progress",
        "PrefixListArn": "arn:aws:ec2:us-west-2:123456789012:prefix-list/pl-0123456abcabcabc1",
        "PrefixListName": "test",
        "MaxEntries": 10,
        "Version": 1,
        "OwnerId": "123456789012"
    }
}
```
For more information, see [Managed prefix lists](https://docs.aws.amazon.com/vpc/latest/userguide/managed-prefix-lists.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteManagedPrefixList](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-managed-prefix-list.html) in *AWS CLI Command Reference*.

## delete-nat-gateway

<a name="ec2_DeleteNatGateway_cli_topic"></a>

The following code example shows how to use delete-nat-gateway.

AWS CLI
To delete a NAT gateway
The following delete-nat-gateway example deletes NAT gateway nat-04ae55e711cec5680.

```
aws ec2 delete-nat-gateway \
    --nat-gateway-id {{nat-04ae55e711cec5680}}
```
Output:

```
{
    "NatGatewayId": "nat-04ae55e711cec5680"
}
```
For more information, see [Work with NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-working-with.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteNatGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-nat-gateway.html) in *AWS CLI Command Reference*.

## delete-network-acl-entry

<a name="ec2_DeleteNetworkAclEntry_cli_topic"></a>

The following code example shows how to use delete-network-acl-entry.

AWS CLI
To delete a network ACL entry
The following delete-network-acl-entry example deletes ingress rule number 100 from the specified network ACL.

```
aws ec2 delete-network-acl-entry \
    --network-acl-id {{acl-5fb85d36}} \
    --ingress \
    --rule-number {{100}}
```
This command produces no output.
For more information, see [Network ACL rules](https://docs.aws.amazon.com/vpc/latest/userguide/nacl-rules.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteNetworkAclEntry](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-network-acl-entry.html) in *AWS CLI Command Reference*.

## delete-network-acl

<a name="ec2_DeleteNetworkAcl_cli_topic"></a>

The following code example shows how to use delete-network-acl.

AWS CLI
To delete a network ACL
The following delete-network-acl example deletes the specified network ACL.

```
aws ec2 delete-network-acl \
    --network-acl-id {{acl-5fb85d36}}
```
This command produces no output.
For more information, see [Delete a network ACL for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/delete-network-acl.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteNetworkAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-network-acl.html) in *AWS CLI Command Reference*.
