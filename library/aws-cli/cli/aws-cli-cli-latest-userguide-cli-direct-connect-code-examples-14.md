---
title: "Direct Connect examples using AWS CLI: delete-direct-connect-gateway-association"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: delete-direct-connect-gateway-association."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-15.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: delete-direct-connect-gateway-association.

## delete-direct-connect-gateway-association

<a name="direct-connect_DeleteDirectConnectGatewayAssociation_cli_topic"></a>

The following code example shows how to use delete-direct-connect-gateway-association.

AWS CLI
To delete a Direct Connect gateway association
The following delete-direct-connect-gateway-association example deletes the Direct Connect gateway association with a transit gateway that has the specified association ID.

```
aws directconnect delete-direct-connect-gateway-association \
    --association-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "directConnectGatewayAssociation": {
        "directConnectGatewayId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "directConnectGatewayOwnerAccount": "123456789012",
        "associationState": "disassociating",
        "associatedGateway": {
            "id": "tgw-095b3b0b54EXAMPLE",
            "type": "transitGateway",
            "ownerAccount": "123456789012",
            "region": "us-west-2"
        },
        "associationId": " be85116d-46eb-4b43-a27a-da0c2ad648deEXAMPLE ",
        "allowedPrefixesToDirectConnectGateway": [
            {
                "cidr": "192.0.1.0/28"
            }
        ]
    }
}
```
For more information, see [Associate or disassociate Direct Connect with a Transit Gateway](https://docs.aws.amazon.com/directconnect/latest/UserGuide/associate-tgw-with-direct-connect-gateway.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DeleteDirectConnectGatewayAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/delete-direct-connect-gateway-association.html) in *AWS CLI Command Reference*.

## delete-direct-connect-gateway

<a name="direct-connect_DeleteDirectConnectGateway_cli_topic"></a>

The following code example shows how to use delete-direct-connect-gateway.

AWS CLI
To delete a Direct Connect gateway
The following delete-direct-connect-gateway example deletes Direct Connect gateway 5f294f92-bafb-4011-916d-9b0bexample.

```
aws directconnect delete-direct-connect-gateway \
    --direct-connect-gateway-id {{5f294f92-bafb-4011-916d-9b0bexample}}
```
Output:

```
{
    "directConnectGateway": {
        "amazonSideAsn": 64512,
        "directConnectGatewayId": "5f294f92-bafb-4011-916d-9b0bexample",
        "ownerAccount": "123456789012",
        "directConnectGatewayName": "DxGateway1",
        "directConnectGatewayState": "deleting"
    }
}
```
For more information, see [Delete a Direct Connect gateway](https://docs.aws.amazon.com/directconnect/latest/UserGuide/delete-direct-connect-gateway.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DeleteDirectConnectGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/delete-direct-connect-gateway.html) in *AWS CLI Command Reference*.

## delete-interconnect

<a name="direct-connect_DeleteInterconnect_cli_topic"></a>

The following code example shows how to use delete-interconnect.

AWS CLI
To delete an interconnect
The following delete-interconnect example deletes the specified interconnect.

```
aws directconnect delete-interconnect \
    --interconnect-id {{dxcon-fgktov66}}
```
Output:

```
{
    "interconnectState": "deleted"
}
```
For more information, see [Direct Connect dedicated and hosted connections](https://docs.aws.amazon.com/directconnect/latest/UserGuide/WorkingWithConnections.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DeleteInterconnect](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/delete-interconnect.html) in *AWS CLI Command Reference*.
