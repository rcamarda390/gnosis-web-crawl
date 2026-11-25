---
title: "Amazon EC2 examples using AWS CLI: associate-ipam-resource-discovery"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: associate-ipam-resource-discovery."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-11.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: associate-ipam-resource-discovery.

## associate-ipam-resource-discovery

<a name="ec2_AssociateIpamResourceDiscovery_cli_topic"></a>

The following code example shows how to use associate-ipam-resource-discovery.

AWS CLI
To associate a resource discovery with an IPAM
The following associate-ipam-resource-discovery example associates a resource discovery with an IPAM. In this example, you are an IPAM delegated admin and a resource discovery has been created and shared with you by another AWS account so that you can use IPAM to manage and monitor resource CIDRs owned by the other account.
Note
To complete this request, you'll need the resource discovery ID which you can get with [describe-ipam-resource-discoveries](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-ipam-resource-discoveries.html) and the IPAM ID which you can get with [describe-ipams](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-ipams.html).The resource discovery that you are associating must have first been shared with your account using AWS RAM.The --region you enter must match the home Region of the IPAM you are associating it with.
To associate the resource discovery with the IPAM, run the following command.

```
aws ec2 associate-ipam-resource-discovery \
    --ipam-id {{ipam-005f921c17ebd5107}} \
    --ipam-resource-discovery-id {{ipam-res-disco-03e0406de76a044ee}} \
    --tag-specifications '{{ResourceType=ipam-resource-discovery,Tags=[{Key=cost-center,Value=cc123}]}}' \
    --region {{us-west-2}}
```
Output:

## associate-ipam-resource-discovery (cont. 1)

```
{
    "IpamResourceDiscoveryAssociation": {
        "OwnerId": "123456789012",
        "IpamResourceDiscoveryAssociationId": "ipam-res-disco-assoc-04382a6346357cf82",
        "IpamResourceDiscoveryAssociationArn": "arn:aws:ec2::123456789012:ipam-resource-discovery-association/ipam-res-disco-assoc-04382a6346357cf82",
        "IpamResourceDiscoveryId": "ipam-res-disco-0365d2977fc1672fe",
        "IpamId": "ipam-005f921c17ebd5107",
        "IpamArn": "arn:aws:ec2::123456789012:ipam/ipam-005f921c17ebd5107",
        "IpamRegion": "us-west-2",
        "IsDefault": false,
        "ResourceDiscoveryStatus": "active",
        "State": "associate-in-progress",
        "Tags": []
    }
}
```
Once you associate a resource discovery, you can monitor and/or manage the IP addresses of resources created by the other accounts. For more information, see [Integrate IPAM with accounts outside of your organization](https://docs.aws.amazon.com/vpc/latest/ipam/enable-integ-ipam-outside-org.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [AssociateIpamResourceDiscovery](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-ipam-resource-discovery.html) in *AWS CLI Command Reference*.

## associate-nat-gateway-address

<a name="ec2_AssociateNatGatewayAddress_cli_topic"></a>

The following code example shows how to use associate-nat-gateway-address.

AWS CLI
To associate an Elastic IP address with a public NAT gateway
The following associate-nat-gateway-address example associates the specified Elastic IP address with the specified public NAT gateway. AWS automatically assigns a secondary private IPv4 address.

```
aws ec2 associate-nat-gateway-address \
    --nat-gateway-id {{nat-1234567890abcdef0}} \
    --allocation-ids {{eipalloc-0be6ecac95EXAMPLE}}
```
Output:

```
{
    "NatGatewayId": "nat-1234567890abcdef0",
    "NatGatewayAddresses": [
        {
            "AllocationId": "eipalloc-0be6ecac95EXAMPLE",
            "NetworkInterfaceId": "eni-09cc4b2558794f7f9",
            "IsPrimary": false,
            "Status": "associating"
        }
    ]
}
```
For more information, see [NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html) in the *Amazon VPC User Guide*.
+  For API details, see [AssociateNatGatewayAddress](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/associate-nat-gateway-address.html) in *AWS CLI Command Reference*.
