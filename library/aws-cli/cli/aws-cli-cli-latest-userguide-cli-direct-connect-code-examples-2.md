---
title: "Direct Connect examples using AWS CLI: allocate-hosted-connection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: allocate-hosted-connection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-3.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: allocate-hosted-connection.

## allocate-hosted-connection

<a name="direct-connect_AllocateHostedConnection_cli_topic"></a>

The following code example shows how to use allocate-hosted-connection.

AWS CLI
To create a hosted connection on an interconnect
The following allocate-hosted-connection example creates a hosted connection on the specified interconnect.

```
aws directconnect allocate-hosted-connection \
    --bandwidth {{500Mbps}} \
    --connection-name {{mydcinterconnect}} \
    --owner-account {{123456789012}} \
    --connection-id {{dxcon-fgktov66}} \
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
+  For API details, see [AllocateHostedConnection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/allocate-hosted-connection.html) in *AWS CLI Command Reference*.

## allocate-private-virtual-interface

<a name="direct-connect_AllocatePrivateVirtualInterface_cli_topic"></a>

The following code example shows how to use allocate-private-virtual-interface.

AWS CLI
To provision a private virtual interface
The following allocate-private-virtual-interface example provisions a private virtual interface to be owned by a different customer.

```
aws directconnect allocate-private-virtual-interface \
    --connection-id {{dxcon-ffjrkx17}} \
    --owner-account {{123456789012}} \
    --new-private-virtual-interface-allocation {{virtualInterfaceName=PrivateVirtualInterface,vlan=1000,asn=65000,authKey=asdf34example,amazonAddress=192.168.1.1/30,customerAddress=192.168.1.2/30}}
```
Output:

## allocate-private-virtual-interface (cont. 1)

```
{
    "virtualInterfaceState": "confirming",
    "asn": 65000,
    "vlan": 1000,
    "customerAddress": "192.168.1.2/30",
    "ownerAccount": "123456789012",
    "connectionId": "dxcon-ffjrkx17",
    "virtualInterfaceId": "dxvif-fgy8orxu",
    "authKey": "asdf34example",
    "routeFilterPrefixes": [],
    "location": "TIVIT",
    "customerRouterConfig": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n  <logical_connection id=\"dxvif-fgy8orxu\">\n  <vlan>1000</vlan>\n  <customer_address>192.168.1.2/30</customer_address>\n  <amazon_address>192.168.1.1/30</amazon_address>\n  <bgp_asn>65000</bgp_asn>\n  <bgp_auth_key>asdf34example</bgp_auth_key>\n  <amazon_bgp_asn>7224</amazon_bgp_asn>\n  <connection_type>private</connection_type>\n</logical_connection>\n",
    "amazonAddress": "192.168.1.1/30",
    "virtualInterfaceType": "private",
    "virtualInterfaceName": "PrivateVirtualInterface"
}
```
For more information, see [Direct Connect virtual interfaces and hosted virtual interfaces](https://docs.aws.amazon.com/directconnect/latest/UserGuide/WorkingWithVirtualInterfaces.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [AllocatePrivateVirtualInterface](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/allocate-private-virtual-interface.html) in *AWS CLI Command Reference*.

## allocate-public-virtual-interface

<a name="direct-connect_AllocatePublicVirtualInterface_cli_topic"></a>

The following code example shows how to use allocate-public-virtual-interface.

AWS CLI
To provision a public virtual interface
The following allocate-public-virtual-interface example provisions a public virtual interface to be owned by a different customer.

```
aws directconnect allocate-public-virtual-interface \
    --connection-id {{dxcon-ffjrkx17}} \
    --owner-account {{123456789012}} \
    --new-public-virtual-interface-allocation {{virtualInterfaceName=PublicVirtualInterface,vlan=2000,asn=65000,authKey=asdf34example,amazonAddress=203.0.113.1/30,customerAddress=203.0.113.2/30,routeFilterPrefixes=[{cidr=203.0.113.0/30},{cidr=203.0.113.4/30}]}}
```
Output:
