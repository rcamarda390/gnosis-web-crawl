---
title: "Amazon EC2 examples using AWS CLI: get-ipam-discovered-public-addresses"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: get-ipam-discovered-public-addresses."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-240.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-242.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: get-ipam-discovered-public-addresses.

## get-ipam-discovered-public-addresses

<a name="ec2_GetIpamDiscoveredPublicAddresses_cli_topic"></a>

The following code example shows how to use get-ipam-discovered-public-addresses.

AWS CLI
To view discovered public IP addresses
The following get-ipam-discovered-public-addresses example shows the discovered public IP addresses for a resource discovery. In this example, you are an IPAM delegated admin and you want to view the IP addresses of resources discovered by IPAM. You can get the resource discovery ID with [describe-ipam-resource-discoveries](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-ipam-resource-discoveries.html).

```
aws ec2 get-ipam-discovered-public-addresses \
    --ipam-resource-discovery-id {{ipam-res-disco-0f4ef577a9f37a162}} \
    --address-region {{us-west-2}}
```
Output:

## get-ipam-discovered-public-addresses (cont. 1)

```
{
    "IpamDiscoveredPublicAddresses": [
        {
            "IpamResourceDiscoveryId": "ipam-res-disco-0f4ef577a9f37a162",
            "AddressRegion": "us-west-2",
            "Address": "54.208.155.7",
            "AddressOwnerId": "123456789012",
            "AssociationStatus": "associated",
            "AddressType": "ec2-public-ip",
            "VpcId": "vpc-073b294916198ce49",
            "SubnetId": "subnet-0b6c8a8839e9a4f15",
            "NetworkInterfaceId": "eni-081c446b5284a5e06",
            "NetworkInterfaceDescription": "",
            "InstanceId": "i-07459a6fca5b35823",
            "Tags": {},
            "NetworkBorderGroup": "us-west-2c",
            "SecurityGroups": [
                {
                    "GroupName": "launch-wizard-2",
                    "GroupId": "sg-0a489dd6a65c244ce"
                }
            ],
            "SampleTime": "2024-04-05T15:13:59.228000+00:00"
        },
        {
            "IpamResourceDiscoveryId": "ipam-res-disco-0f4ef577a9f37a162",
            "AddressRegion": "us-west-2",
            "Address": "44.201.251.218",
            "AddressOwnerId": "123456789111",
            "AssociationStatus": "associated",
            "AddressType": "ec2-public-ip",
            "VpcId": "vpc-6c31a611",
            "SubnetId": "subnet-062f47608b99834b1",
            "NetworkInterfaceId": "eni-024845359c2c3ae9b",
            "NetworkInterfaceDescription": "",
            "InstanceId": "i-04ef786d9c4e03f41",
            "Tags": {},
            "NetworkBorderGroup": "us-west-2a",
            "SecurityGroups": [
                {
                    "GroupName": "launch-wizard-32",
                    "GroupId": "sg-0ed1a426e96a68374"
                }
            ],
            "SampleTime": "2024-04-05T15:13:59.145000+00:00"
        }
    ]
}
```
For more information, see [View public IP insights](https://docs.aws.amazon.com/vpc/latest/ipam/view-public-ip-insights.html) in the *Amazon VPC IPAM User Guide*.

## get-ipam-discovered-public-addresses (cont. 2)

+  For API details, see [GetIpamDiscoveredPublicAddresses](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/get-ipam-discovered-public-addresses.html) in *AWS CLI Command Reference*.

## get-ipam-discovered-resource-cidrs

<a name="ec2_GetIpamDiscoveredResourceCidrs_cli_topic"></a>

The following code example shows how to use get-ipam-discovered-resource-cidrs.

AWS CLI
To view the IP address CIDRs discovered by an IPAM
The following get-ipam-discovered-resource-cidrs example lists the IP addresses for resources that the IPAM is discovering. In this example, you're an IPAM delegated admin who wants to view details related to these IP address CIDRs.
To complete this request, the resource discovery you choose must be associated with the IPAM, and the --resource-region is the AWS Region where the resource was created.

```
aws ec2 get-ipam-discovered-resource-cidrs \
    --ipam-resource-discovery-id {{ipam-res-disco-0365d2977fc1672fe}} \
    --resource-region {{us-west-2}}
```
Output:
