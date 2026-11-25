---
title: "Amazon EC2 examples using AWS CLI: delete-network-interface-permission"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-network-interface-permission."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-86.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-88.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-network-interface-permission.

## delete-network-interface-permission

<a name="ec2_DeleteNetworkInterfacePermission_cli_topic"></a>

The following code example shows how to use delete-network-interface-permission.

AWS CLI
To delete a network interface permission
The following delete-network-interface-permission example deletes the specified network interface permission.

```
aws ec2 delete-network-interface-permission \
    --network-interface-permission-id {{eni-perm-06fd19020ede149ea}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Elastic network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DeleteNetworkInterfacePermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-network-interface-permission.html) in *AWS CLI Command Reference*.

## delete-network-interface

<a name="ec2_DeleteNetworkInterface_cli_topic"></a>

The following code example shows how to use delete-network-interface.

AWS CLI
To delete a network interface
The following delete-network-interface example deletes the specified network interface.

```
aws ec2 delete-network-interface \
    --network-interface-id {{eni-e5aa89a3}}
```
This command produces no output.
For more information, see [Delete a network interface](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/delete_eni.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DeleteNetworkInterface](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-network-interface.html) in *AWS CLI Command Reference*.

## delete-placement-group

<a name="ec2_DeletePlacementGroup_cli_topic"></a>

The following code example shows how to use delete-placement-group.

AWS CLI
To delete a placement group
The following delete-placement-group example deletes the specified placement group.

```
aws ec2 delete-placement-group \
    --group-name {{my-cluster}}
```
This command produces no output.
For more information, see [Delete a placement group](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/delete-placement-group.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DeletePlacementGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-placement-group.html) in *AWS CLI Command Reference*.

## delete-queued-reserved-instances

<a name="ec2_DeleteQueuedReservedInstances_cli_topic"></a>

The following code example shows how to use delete-queued-reserved-instances.

AWS CLI
To delete a queued purchase
The following delete-queued-reserved-instances example deletes the specified Reserved Instance, which was queued for purchase.

```
aws ec2 delete-queued-reserved-instances \
    --reserved-instances-ids {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "SuccessfulQueuedPurchaseDeletions": [
        {
            "ReservedInstancesId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        }
    ],
    "FailedQueuedPurchaseDeletions": []
}
```
For more information, see [Cancel a queued purchase](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-concepts-buying.html#cancel-queued-purchase) in the *Amazon EC2 User Guide*.
+  For API details, see [DeleteQueuedReservedInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-queued-reserved-instances.html) in *AWS CLI Command Reference*.

## delete-route-table

<a name="ec2_DeleteRouteTable_cli_topic"></a>

The following code example shows how to use delete-route-table.

AWS CLI
To delete a route table
The following delete-route-table example deletes the specified route table.

```
aws ec2 delete-route-table \
    --route-table-id {{rtb-22574640}}
```
This command produces no output.
For more information, see [Configure route tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteRouteTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-route-table.html) in *AWS CLI Command Reference*.
