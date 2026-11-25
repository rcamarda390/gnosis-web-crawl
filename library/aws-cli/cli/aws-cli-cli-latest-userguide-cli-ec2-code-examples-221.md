---
title: "Amazon EC2 examples using AWS CLI: disable-vpc-classic-link-dns-support"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: disable-vpc-classic-link-dns-support."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-220.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-222.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: disable-vpc-classic-link-dns-support.

## disable-vpc-classic-link-dns-support

<a name="ec2_DisableVpcClassicLinkDnsSupport_cli_topic"></a>

The following code example shows how to use disable-vpc-classic-link-dns-support.

AWS CLI
To disable ClassicLink DNS support for a VPC
The following disable-vpc-classic-link-dns-support example disables ClassicLink DNS support for vpc-88888888.

```
aws ec2 disable-vpc-classic-link-dns-support \
    --vpc-id {{vpc-88888888}}
```
Output:

```
{
    "Return": true
}
```
+  For API details, see [DisableVpcClassicLinkDnsSupport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-vpc-classic-link-dns-support.html) in *AWS CLI Command Reference*.

## disable-vpc-classic-link

<a name="ec2_DisableVpcClassicLink_cli_topic"></a>

The following code example shows how to use disable-vpc-classic-link.

AWS CLI
To disable ClassicLink for a VPC
The following disable-vpc-classic-link example disables ClassicLink for vpc-88888888.

```
aws ec2 disable-vpc-classic-link \
    --vpc-id {{vpc-88888888}}
```
Output:

```
{
    "Return": true
}
```
+  For API details, see [DisableVpcClassicLink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disable-vpc-classic-link.html) in *AWS CLI Command Reference*.

## disassociate-address

<a name="ec2_DisassociateAddress_cli_topic"></a>

The following code example shows how to use disassociate-address.

AWS CLI
Example 1: To disassociate an Elastic IP address in EC2-Classic
The following disassociate-address example disassociates an Elastic IP address from an instance in EC2-Classic.

```
aws ec2 disassociate-address \
    --public-ip {{198.51.100.0}}
```
This command produces no output.
For more information, see [Elastic IP addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the *Amazon EC2 User Guide*.
Example 2: To disassociate an Elastic IP address in EC2-VPC
The following disassociate-address example disassociates an Elastic IP address from an instance in a VPC.

```
aws ec2 disassociate-address \
    --association-id {{eipassoc-2bebb745}}
```
This command produces no output.
For more information, see [Elastic IP addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DisassociateAddress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disassociate-address.html) in *AWS CLI Command Reference*.

## disassociate-client-vpn-target-network

<a name="ec2_DisassociateClientVpnTargetNetwork_cli_topic"></a>

The following code example shows how to use disassociate-client-vpn-target-network.

AWS CLI
To disassociate a network from a Client VPN endpoint
The following disassociate-client-vpn-target-network example disassociates the target network that's associated with the cvpn-assoc-12312312312312312 association ID for the specified Client VPN endpoint.

```
aws ec2 disassociate-client-vpn-target-network \
    --client-vpn-endpoint-id {{cvpn-endpoint-123456789012abcde}} \
    --association-id {{cvpn-assoc-12312312312312312}}
```
Output:

```
{
    "AssociationId": "cvpn-assoc-12312312312312312",
    "Status": {
        "Code": "disassociating"
    }
}
```
For more information, see [Target Networks](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/cvpn-working-target.html) in the *AWS Client VPN Administrator Guide*.
+  For API details, see [DisassociateClientVpnTargetNetwork](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/disassociate-client-vpn-target-network.html) in *AWS CLI Command Reference*.
