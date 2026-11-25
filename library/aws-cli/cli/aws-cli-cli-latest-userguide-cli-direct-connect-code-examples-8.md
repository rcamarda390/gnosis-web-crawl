---
title: "Direct Connect examples using AWS CLI: create-direct-connect-gateway-association-proposal"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: create-direct-connect-gateway-association-proposal."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-9.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: create-direct-connect-gateway-association-proposal.

## create-direct-connect-gateway-association-proposal

<a name="direct-connect_CreateDirectConnectGatewayAssociationProposal_cli_topic"></a>

The following code example shows how to use create-direct-connect-gateway-association-proposal.

AWS CLI
To create a proposal to associate the specified transit gateway with the specified Direct Connect gateway
The following create-direct-connect-gateway-association-proposal example creates a proposal that associates the specified transit gateway with the specified Direct Connect gateway.

```
aws directconnect create-direct-connect-gateway-association-proposal \
    --direct-connect-gateway-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --direct-connect-gateway-owner-account {{123456789012}} \
    --gateway-id {{tgw-02f776b1a7EXAMPLE}} \
    --add-allowed-prefixes-to-direct-connect-gateway {{cidr=192.168.1.0/30}}
```
Output:

```
{
    "directConnectGatewayAssociationProposal": {
        "proposalId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "directConnectGatewayId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "directConnectGatewayOwnerAccount": "123456789012",
        "proposalState": "requested",
        "associatedGateway": {
            "id": "tgw-02f776b1a7EXAMPLE",
            "type": "transitGateway",
            "ownerAccount": "123456789012",
            "region": "us-west-2"
        },
        "requestedAllowedPrefixesToDirectConnectGateway": [
            {
                "cidr": "192.168.1.0/30"
            }
        ]
    }
}
```
For more information, see [Create a Transit Gateway and Direct Connect association proposal](https://docs.aws.amazon.com/directconnect/latest/UserGuide/multi-account-tgw-create-proposal.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [CreateDirectConnectGatewayAssociationProposal](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/create-direct-connect-gateway-association-proposal.html) in *AWS CLI Command Reference*.

## create-direct-connect-gateway-association

<a name="direct-connect_CreateDirectConnectGatewayAssociation_cli_topic"></a>

The following code example shows how to use create-direct-connect-gateway-association.

AWS CLI
To associate a virtual private gateway with a Direct Connect gateway
The following create-direct-connect-gateway-association example associates virtual private gateway vgw-6efe725e with Direct Connect gateway 5f294f92-bafb-4011-916d-9b0bexample. You must run the command in the region in which the virtual private gateway is located.

```
aws directconnect create-direct-connect-gateway-association \
    --direct-connect-gateway-id {{5f294f92-bafb-4011-916d-9b0bexample}} \
    --virtual-gateway-id {{vgw-6efe725e}}
```
Output:

```
{
    "directConnectGatewayAssociation": {
        "associationState": "associating",
        "virtualGatewayOwnerAccount": "123456789012",
        "directConnectGatewayId": "5f294f92-bafb-4011-916d-9b0bexample",
        "virtualGatewayId": "vgw-6efe725e",
        "virtualGatewayRegion": "us-west-2"
    }
}
```
For more information, see [Associate or disassociate Direct Connect virtual private gateways](https://docs.aws.amazon.com/directconnect/latest/UserGuide/associate-vgw-with-direct-connect-gateway.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [CreateDirectConnectGatewayAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/create-direct-connect-gateway-association.html) in *AWS CLI Command Reference*.
