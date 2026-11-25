---
title: "Direct Connect examples using AWS CLI: associate-hosted-connection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: associate-hosted-connection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-6.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: associate-hosted-connection.

## associate-hosted-connection

<a name="direct-connect_AssociateHostedConnection_cli_topic"></a>

The following code example shows how to use associate-hosted-connection.

AWS CLI
To associate a hosted connection with a LAG
The following associate-hosted-connection example associates the specified hosted connection with the specified LAG.

```
aws directconnect associate-hosted-connection \
    --parent-connection-id {{dxlag-fhccu14t}} \
    --connection-id {{dxcon-fg9607vm}}
```
Output:

```
{
    "partnerName": "TIVIT",
    "vlan": 101,
    "ownerAccount": "123456789012",
    "connectionId": "dxcon-fg9607vm",
    "lagId": "dxlag-fhccu14t",
    "connectionState": "ordering",
    "bandwidth": "500Mbps",
    "location": "TIVIT",
    "connectionName": "mydcinterconnect",
    "region": "us-west-2"
}
```
For more information, see [Direct Connect link aggregation groups (LAGs)](https://docs.aws.amazon.com/directconnect/latest/UserGuide/lags.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [AssociateHostedConnection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/associate-hosted-connection.html) in *AWS CLI Command Reference*.

## associate-virtual-interface

<a name="direct-connect_AssociateVirtualInterface_cli_topic"></a>

The following code example shows how to use associate-virtual-interface.

AWS CLI
To associate a virtual interface with a connection
The following associate-virtual-interface example associates the specified virtual interface with the specified LAG. Alternatively, to associate the virtual interface with a connection, specify the ID of an AWS Direct Connect connection for --connection-id; for example, dxcon-ffnikghc.

```
aws directconnect associate-virtual-interface \
    --connection-id {{dxlag-ffjhj9lx}} \
    --virtual-interface-id {{dxvif-fgputw0j}}
```
Output:

## associate-virtual-interface (cont. 1)

```
{
    "virtualInterfaceState": "pending",
    "asn": 65000,
    "vlan": 123,
    "customerAddress": "169.254.255.2/30",
    "ownerAccount": "123456789012",
    "connectionId": "dxlag-ffjhj9lx",
    "addressFamily": "ipv4",
    "virtualGatewayId": "vgw-38e90b51",
    "virtualInterfaceId": "dxvif-fgputw0j",
    "authKey": "0x123pK5_VBqv.UQ3kJ4123_",
    "routeFilterPrefixes": [],
    "location": "CSVA1",
    "bgpPeers": [
        {
            "bgpStatus": "down",
            "customerAddress": "169.254.255.2/30",
            "addressFamily": "ipv4",
            "authKey": "0x123pK5_VBqv.UQ3kJ4123_",
            "bgpPeerState": "deleting",
            "amazonAddress": "169.254.255.1/30",
            "asn": 65000
        },
        {
            "bgpStatus": "down",
            "customerAddress": "169.254.255.2/30",
            "addressFamily": "ipv4",
            "authKey": "0x123pK5_VBqv.UQ3kJ4123_",
            "bgpPeerState": "pending",
            "amazonAddress": "169.254.255.1/30",
            "asn": 65000
        }
    ],
    "customerRouterConfig": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<logical_connection id=\"dxvif-fgputw0j\">\n  <vlan>123</vlan>\n  <customer_address>169.254.255.2/30</customer_address>\n  <amazon_address>169.254.255.1/30</amazon_address>\n  <bgp_asn>65000</bgp_asn>\n  <bgp_auth_key>0x123pK5_VBqv.UQ3kJ4123_</bgp_auth_key>\n  <amazon_bgp_asn>7224</amazon_bgp_asn>\n  <connection_type>private</connection_type>\n</logical_connection>\n",
    "amazonAddress": "169.254.255.1/30",
    "virtualInterfaceType": "private",
    "virtualInterfaceName": "VIF1A"
}
```
For more information, see [Direct Connect virtual interfaces and hosted virtual interfaces](https://docs.aws.amazon.com/directconnect/latest/UserGuide/WorkingWithVirtualInterfaces.html) in the *AWS Direct Connect User Guide*.

## associate-virtual-interface (cont. 2)

+  For API details, see [AssociateVirtualInterface](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/associate-virtual-interface.html) in *AWS CLI Command Reference*.
