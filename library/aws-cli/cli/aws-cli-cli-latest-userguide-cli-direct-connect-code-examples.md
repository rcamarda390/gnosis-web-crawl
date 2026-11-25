---
title: "Direct Connect examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-2.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Direct Connect.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## accept-direct-connect-gateway-association-proposal

<a name="direct-connect_AcceptDirectConnectGatewayAssociationProposal_cli_topic"></a>

The following code example shows how to use accept-direct-connect-gateway-association-proposal.

AWS CLI
To accept a gateway association proposal
The following accept-direct-connect-gateway-association-proposal example accepts the specified proposal.

```
aws directconnect accept-direct-connect-gateway-association-proposal \
    --direct-connect-gateway-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --proposal-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --associated-gateway-owner-account {{123456789012}}
```
Output:

```
{
    "directConnectGatewayAssociation": {
        "directConnectGatewayId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "directConnectGatewayOwnerAccount": "123456789012",
        "associationState": "associating",
        "associatedGateway": {
            "id": "tgw-02f776b1a7EXAMPLE",
            "type": "transitGateway",
            "ownerAccount": "123456789012",
            "region": "us-west-2"
        },
        "associationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
        "allowedPrefixesToDirectConnectGateway": [
            {
                "cidr": "192.168.1.0/30"
            }
        ]
    }
}
```
For more information, see [Accept or reject a Transit Gateway and Direct Connect association proposal](https://docs.aws.amazon.com/directconnect/latest/UserGuide/multi-account-tgw-accept-reject-proposal.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [AcceptDirectConnectGatewayAssociationProposal](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/accept-direct-connect-gateway-association-proposal.html) in *AWS CLI Command Reference*.

## allocate-connection-on-interconnect

<a name="direct-connect_AllocateConnectionOnInterconnect_cli_topic"></a>

The following code example shows how to use allocate-connection-on-interconnect.

AWS CLI
To create a hosted connection on an interconnect
The following allocate-connection-on-interconnect example creates a hosted connection on an interconnect.

```
aws directconnect allocate-connection-on-interconnect \
    --bandwidth {{500Mbps}} \
    --connection-name {{mydcinterconnect}} \
    --owner-account {{123456789012}} \
    --interconnect-id {{dxcon-fgktov66}} \
    --vlan {{101}}
```
Output:

```
{
    "partnerName": "TIVIT",
    "vlan": 101,
    "ownerAccount": "123456789012",
    "connectionId": "dxcon-ffzc51m1",
    "connectionState": "ordering",
    "bandwidth": "500Mbps",
    "location": "TIVIT",
    "connectionName": "mydcinterconnect",
    "region": "us-west-2"
}
```
For more information, see [Hosted Direct Connect connections](https://docs.aws.amazon.com/directconnect/latest/UserGuide/hosted_connection.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [AllocateConnectionOnInterconnect](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/allocate-connection-on-interconnect.html) in *AWS CLI Command Reference*.
