---
title: "Amazon EC2 examples using AWS CLI: describe-ipam-resource-discoveries (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-ipam-resource-discoveries (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-150.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-152.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-ipam-resource-discoveries (cont. 1).

## describe-ipam-resource-discoveries (cont. 1)

```
{
    "IpamResourceDiscoveries": [
        {
            "OwnerId": "123456789012",
            "IpamResourceDiscoveryId": "ipam-res-disco-0f8bdee9067137c0d",
            "IpamResourceDiscoveryArn": "arn:aws:ec2::123456789012:ipam-resource-discovery/ipam-res-disco-0f8bdee9067137c0d",
            "IpamResourceDiscoveryRegion": "us-west-2",
            "OperatingRegions": [
                {
                    "RegionName": "us-west-2"
                }
            ],
            "IsDefault": false,
            "State": "create-complete",
            "Tags": []
    }
]
}
```
For more information, see [Integrate IPAM with accounts outside of your organization](https://docs.aws.amazon.com/vpc/latest/ipam/enable-integ-ipam-outside-org.html) in the *Amazon VPC IPAM User Guide*.
Example 2: To view only resource discovery IDs
The following describe-ipam-resource-discoveries example lists the ID of the resource discovery in your AWS account. You can have one resource discovery per AWS Region.

```
aws ec2 describe-ipam-resource-discoveries \
    --query {{"IpamResourceDiscoveries[*].IpamResourceDiscoveryId"}}
```
Output:

```
[
    "ipam-res-disco-0481e39b242860333"
]
```
For more information, see [Integrate IPAM with accounts outside of your organization](https://docs.aws.amazon.com/vpc/latest/ipam/enable-integ-ipam-outside-org.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [DescribeIpamResourceDiscoveries](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-ipam-resource-discoveries.html) in *AWS CLI Command Reference*.

## describe-ipam-resource-discovery-associations

<a name="ec2_DescribeIpamResourceDiscoveryAssociations_cli_topic"></a>

The following code example shows how to use describe-ipam-resource-discovery-associations.

AWS CLI
To view all resource discovery associations with your IPAM
The following describe-ipam-resource-discovery-associations example lists the resource discovery associations in your AWS account. In this example, you're a IPAM delegated admin who has associated resource discoveries with your IPAM to integrate other accounts with your IPAM. You've noticed that your IPAM is not discovering the resources in the operating Regions of the resource discovery as expected. You want to check the status and state of the resource discovery to ensure that the account that created it is still active and the resource discovery is still being shared.
The --region must be the home Region of your IPAM.

```
aws ec2 describe-ipam-resource-discovery-associations \
    --region {{us-west-2}}
```
Output:
