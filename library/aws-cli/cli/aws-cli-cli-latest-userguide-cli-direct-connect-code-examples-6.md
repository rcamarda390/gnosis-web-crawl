---
title: "Direct Connect examples using AWS CLI: confirm-connection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: confirm-connection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-7.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: confirm-connection.

## confirm-connection

<a name="direct-connect_ConfirmConnection_cli_topic"></a>

The following code example shows how to use confirm-connection.

AWS CLI
To confirm the creation of a hosted connection on an interconnect
The following confirm-connection example confirms the creation of a hosted connection on an interconnect.

```
aws directconnect confirm-connection \
    --connection-id {{dxcon-fg2wi7hy}}
```
Output:

```
{
    "connectionState": "pending"
}
```
For more information, see [Accept a Direct Connect hosted connection](https://docs.aws.amazon.com/directconnect/latest/UserGuide/accept-hosted-connection.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [ConfirmConnection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/confirm-connection.html) in *AWS CLI Command Reference*.

## confirm-private-virtual-interface

<a name="direct-connect_ConfirmPrivateVirtualInterface_cli_topic"></a>

The following code example shows how to use confirm-private-virtual-interface.

AWS CLI
To accept ownership of a private virtual interface
The following confirm-private-virtual-interface example accepts ownership of a private virtual interface created by another customer.

```
aws directconnect confirm-private-virtual-interface \
    --virtual-interface-id {{dxvif-fgy8orxu}} \
    --virtual-gateway-id {{vgw-e4a47df9}}
```
Output:

```
{
    "virtualInterfaceState": "pending"
}
```
For more information, see [Accept a hosted Direct Connect virtual interface](https://docs.aws.amazon.com/directconnect/latest/UserGuide/accepthostedvirtualinterface.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [ConfirmPrivateVirtualInterface](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/confirm-private-virtual-interface.html) in *AWS CLI Command Reference*.

## confirm-public-virtual-interface

<a name="direct-connect_ConfirmPublicVirtualInterface_cli_topic"></a>

The following code example shows how to use confirm-public-virtual-interface.

AWS CLI
To accept ownership of a public virtual interface
The following confirm-public-virtual-interface example accepts ownership of a public virtual interface created by another customer.

```
aws directconnect confirm-public-virtual-interface \
    --virtual-interface-id {{dxvif-fg9xo9vp}}
```
Output:

```
{
    "virtualInterfaceState": "verifying"
}
```
For more information, see [Accept a hosted Direct Connect virtual interface](https://docs.aws.amazon.com/directconnect/latest/UserGuide/accepthostedvirtualinterface.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [ConfirmPublicVirtualInterface](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/confirm-public-virtual-interface.html) in *AWS CLI Command Reference*.

## confirm-transit-virtual-interface

<a name="direct-connect_ConfirmTransitVirtualInterface_cli_topic"></a>

The following code example shows how to use confirm-transit-virtual-interface.

AWS CLI
To accept ownership of a transit virtual interface
The following confirm-transit-virtual-interface example accepts ownership of a transit virtual interface created by another customer.

```
aws directconnect confirm-transit-virtual-interface \
    --virtual-interface-id {{dxvif-fEXAMPLE}} \
    --direct-connect-gateway-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "virtualInterfaceState": "pending"
}
```
For more information, see [Accepting a Hosted Virtual Interface](https://docs.aws.amazon.com/directconnect/latest/UserGuide/accepthostedvirtualinterface.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [ConfirmTransitVirtualInterface](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/confirm-transit-virtual-interface.html) in *AWS CLI Command Reference*.
