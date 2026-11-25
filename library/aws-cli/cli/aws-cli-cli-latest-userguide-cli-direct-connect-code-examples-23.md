---
title: "Direct Connect examples using AWS CLI: describe-virtual-interfaces (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: describe-virtual-interfaces (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-22.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-24.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: describe-virtual-interfaces (cont. 1).

## describe-virtual-interfaces (cont. 1)

```
{
    "virtualInterfaces": [
        {
            "virtualInterfaceState": "down",
            "asn": 65000,
            "vlan": 101,
            "customerAddress": "192.168.1.2/30",
            "ownerAccount": "123456789012",
            "connectionId": "dxcon-ffjrkx17",
            "virtualGatewayId": "vgw-aba37db6",
            "virtualInterfaceId": "dxvif-ffhhk74f",
            "authKey": "asdf34example",
            "routeFilterPrefixes": [],
            "location": "TIVIT",
            "customerRouterConfig": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<logical_connection id=\"dxvif-ffhhk74f\">\n  <vlan>101</vlan>\n  <customer_address>192.168.1.2/30</customer_address>\n  <amazon_address>192.168.1.1/30</amazon_address>\n  <bgp_asn>65000</bgp_asn>\n  <bgp_auth_key>asdf34example</bgp_auth_key>\n  <amazon_bgp_asn>7224</amazon_bgp_asn>\n  <connection_type>private</connection_type>\n</logical_connection>\n",
            "amazonAddress": "192.168.1.1/30",
            "virtualInterfaceType": "private",
            "virtualInterfaceName": "PrivateVirtualInterface"
        },
        {
            "virtualInterfaceState": "verifying",
            "asn": 65000,
            "vlan": 2000,
            "customerAddress": "203.0.113.2/30",
            "ownerAccount": "123456789012",
            "connectionId": "dxcon-ffjrkx17",
            "virtualGatewayId": "",
            "virtualInterfaceId": "dxvif-fgh0hcrk",
            "authKey": "asdf34example",
            "routeFilterPrefixes": [
                {
                    "cidr": "203.0.113.4/30"
                },
                {
                    "cidr": "203.0.113.0/30"
                }
            ],
            "location": "TIVIT",
            "customerRouterConfig": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<logical_connection id=\"dxvif-fgh0hcrk\">\n  <vlan>2000</vlan>\n  <customer_address>203.0.113.2/30</customer_address>\n  <amazon_address>203.0.113.1/30</amazon_address>\n  <bgp_asn>65000</bgp_asn>\n  <bgp_auth_key>asdf34example</bgp_auth_key>\n  <amazon_bgp_asn>7224</amazon_bgp_asn>\n  <connection_type>public</connection_type>\n</logical_connection>\n",
            "amazonAddress": "203.0.113.1/30",
            "virtualInterfaceType": "public",
            "virtualInterfaceName": "PublicVirtualInterface"
        }
    ]
}
```

## describe-virtual-interfaces (cont. 2)

For more information, see [View Direct Connect virtual interface details](https://docs.aws.amazon.com/directconnect/latest/UserGuide/viewvifdetails.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DescribeVirtualInterfaces](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/describe-virtual-interfaces.html) in *AWS CLI Command Reference*.

## disassociate-connection-from-lag

<a name="direct-connect_DisassociateConnectionFromLag_cli_topic"></a>

The following code example shows how to use disassociate-connection-from-lag.

AWS CLI
To disassociate a connection from a LAG
The following disassociate-connection-from-lag example disassociates the specified connection from the specified LAG.

```
aws directconnect disassociate-connection-from-lag \
    --lag-id {{dxlag-fhccu14t}} \
    --connection-id {{dxcon-fg9607vm}}
```
Output:

```
{
    "ownerAccount": "123456789012",
    "connectionId": "dxcon-fg9607vm",
    "connectionState": "requested",
    "bandwidth": "1Gbps",
    "location": "EqDC2",
    "connectionName": "Con2ForLag",
    "region": "us-west-2"
}
```
For more information, see [Disassociate a connection from a LAG at a Direct Connect endpoint](https://docs.aws.amazon.com/directconnect/latest/UserGuide/disassociate-connection-from-lag.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DisassociateConnectionFromLag](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/disassociate-connection-from-lag.html) in *AWS CLI Command Reference*.
