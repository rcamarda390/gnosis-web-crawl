---
title: "Direct Connect examples using AWS CLI: create-direct-connect-gateway"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: create-direct-connect-gateway."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-10.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: create-direct-connect-gateway.

## create-direct-connect-gateway

<a name="direct-connect_CreateDirectConnectGateway_cli_topic"></a>

The following code example shows how to use create-direct-connect-gateway.

AWS CLI
To create a Direct Connect gateway
The following create-direct-connect-gateway example creates a Direct Connect gateway with the name DxGateway1.

```
aws directconnect create-direct-connect-gateway \
    --direct-connect-gateway-name {{"DxGateway1"}}
```
Output:

```
{
    "directConnectGateway": {
        "amazonSideAsn": 64512,
        "directConnectGatewayId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "ownerAccount": "123456789012",
        "directConnectGatewayName": "DxGateway1",
        "directConnectGatewayState": "available"
    }
}
```
For more information, see [Create a Direct Connect gateway](https://docs.aws.amazon.com/directconnect/latest/UserGuide/create-direct-connect-gateway.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [CreateDirectConnectGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/create-direct-connect-gateway.html) in *AWS CLI Command Reference*.

## create-interconnect

<a name="direct-connect_CreateInterconnect_cli_topic"></a>

The following code example shows how to use create-interconnect.

AWS CLI
To create an interconnect between a partner's network and AWS
The following create-interconnect example creates an interconnect between an AWS Direct Connect partner's network and a specific AWS Direct Connect location.

```
aws directconnect create-interconnect \
    --interconnect-name {{"1G Interconnect to AWS"}} \
    --bandwidth {{1Gbps}} \
    --location {{TIVIT}}
```
Output:

```
{
    "region": "us-west-2",
    "bandwidth": "1Gbps",
    "location": "TIVIT",
    "interconnectName": "1G Interconnect to AWS",
    "interconnectId": "dxcon-fgktov66",
    "interconnectState": "requested"
}
```
For more information, see [Hosted Direct Connect connections](https://docs.aws.amazon.com/directconnect/latest/UserGuide/hosted_connection.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [CreateInterconnect](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/create-interconnect.html) in *AWS CLI Command Reference*.

## create-lag

<a name="direct-connect_CreateLag_cli_topic"></a>

The following code example shows how to use create-lag.

AWS CLI
Example 1: To create a LAG with new connections
The following create-lag example creates a LAG and requests two new AWS Direct Connect connections for the LAG with a bandwidth of 1 Gbps.

```
aws directconnect create-lag \
    --location {{CSVA1}} \
    --number-of-connections {{2}} \
    --connections-bandwidth {{1Gbps}} \
    --lag-name {{1GBLag}}
```
Output:
