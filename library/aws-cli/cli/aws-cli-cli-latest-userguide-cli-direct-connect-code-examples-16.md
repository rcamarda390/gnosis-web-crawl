---
title: "Direct Connect examples using AWS CLI: describe-connection-loa (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: describe-connection-loa (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-17.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: describe-connection-loa (cont. 1).

## describe-connection-loa (cont. 1)

```
certutil -decode myLoaCfa.base64 myLoaCfa.pdf
```
For more information, see [Download the Direct Connect LOA-CFA](https://docs.aws.amazon.com/directconnect/latest/UserGuide/download-loa-cfa.html) in the *AWS Direct Connect User Guide*.
For more information about controlling AWS CLI output, see [Controlling command output in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output.md) in the *AWS Command Line Interface User Guide*.
+  For API details, see [DescribeConnectionLoa](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/describe-connection-loa.html) in *AWS CLI Command Reference*.

## describe-connections-on-interconnect

<a name="direct-connect_DescribeConnectionsOnInterconnect_cli_topic"></a>

The following code example shows how to use describe-connections-on-interconnect.

AWS CLI
To list connections on an interconnect
The following describe-connections-on-interconnect example lists connections that have been provisioned on the given interconnect.

```
aws directconnect describe-connections-on-interconnect \
    --interconnect-id {{dxcon-fgktov66}}
```
Output:

```
{
    "connections": [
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
    ]
}
```
For more information, see [Hosted Direct Connect connections](https://docs.aws.amazon.com/directconnect/latest/UserGuide/hosted_connection.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DescribeConnectionsOnInterconnect](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/describe-connections-on-interconnect.html) in *AWS CLI Command Reference*.

## describe-connections

<a name="direct-connect_DescribeConnections_cli_topic"></a>

The following code example shows how to use describe-connections.

AWS CLI
To list all connections in the current region
The following describe-connections example lists all connections in the current region.

```
aws directconnect describe-connections
```
Output:

```
{
    "connections": [
        {
            "awsDevice": "EqDC2-123h49s71dabc",
            "ownerAccount": "123456789012",
            "connectionId": "dxcon-fguhmqlc",
            "lagId": "dxlag-ffrz71kw",
            "connectionState": "down",
            "bandwidth": "1Gbps",
            "location": "EqDC2",
            "connectionName": "My_Connection",
            "loaIssueTime": 1491568964.0,
            "region": "us-west-2"
        }
    ]
}
```
For more information, see [View Direct Connect connection details](https://docs.aws.amazon.com/directconnect/latest/UserGuide/viewdetails.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DescribeConnections](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/describe-connections.html) in *AWS CLI Command Reference*.

## describe-direct-connect-gateway-association-proposals

<a name="direct-connect_DescribeDirectConnectGatewayAssociationProposals_cli_topic"></a>

The following code example shows how to use describe-direct-connect-gateway-association-proposals.

AWS CLI
To describe your Direct Connect gateway association proposals
The following describe-direct-connect-gateway-association-proposals example displays details about your Direct Connect gateway association proposals.

```
aws directconnect describe-direct-connect-gateway-association-proposals
```
Output:
