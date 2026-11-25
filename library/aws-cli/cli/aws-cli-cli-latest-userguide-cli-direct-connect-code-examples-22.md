---
title: "Direct Connect examples using AWS CLI: describe-loa (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: describe-loa (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-21.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-23.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: describe-loa (cont. 1).

## describe-loa (cont. 1)

```
certutil -decode myLoaCfa.base64 myLoaCfa.pdf
```
For more information, see [Download the Direct Connect LOA-CFA](https://docs.aws.amazon.com/directconnect/latest/UserGuide/download-loa-cfa.html) in the *AWS Direct Connect User Guide*.
For more information about controlling AWS CLI output, see [Controlling command output in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output.md) in the *AWS Command Line Interface User Guide*.
+  For API details, see [DescribeLoa](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/describe-loa.html) in *AWS CLI Command Reference*.

## describe-locations

<a name="direct-connect_DescribeLocations_cli_topic"></a>

The following code example shows how to use describe-locations.

AWS CLI
To list AWS Direct Connect partners and locations
The following describe-locations example lists AWS Direct Connect partners and locations in the current region.

```
aws directconnect describe-locations
```
Output:

```
{
    "locations": [
        {
            "locationName": "NAP do Brasil, Barueri, Sao Paulo",
            "locationCode": "TNDB"
        },
        {
            "locationName": "Tivit - Site Transamerica (Sao Paulo)",
            "locationCode": "TIVIT"
        }
    ]
}
```
For more information, see [Requesting cross connects at Direct Connect locations](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Colocation.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DescribeLocations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/describe-locations.html) in *AWS CLI Command Reference*.

## describe-tags

<a name="direct-connect_DescribeTags_cli_topic"></a>

The following code example shows how to use describe-tags.

AWS CLI
To describe tags for your AWS Direct Connect resources
The following describe-tags example describes the tags for the connection dxcon-abcabc12.

```
aws directconnect describe-tags \
    --resource-arns {{arn:aws:directconnect:us-west-2:123456789012:dxcon/dxcon-abcabc12}}
```
Output:

```
{
    "resourceTags": [
        {
            "resourceArn": "arn:aws:directconnect:us-west-2:123456789012:dxcon/dxcon-abcabc12",
            "tags": [
                {
                    "value": "VAConnection",
                    "key": "Name"
                }
            ]
        }
    ]
}
```
For more information, see [Tag AWS Direct Connect resources](https://docs.aws.amazon.com/directconnect/latest/UserGuide/using-tags.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DescribeTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/describe-tags.html) in *AWS CLI Command Reference*.

## describe-virtual-gateways

<a name="direct-connect_DescribeVirtualGateways_cli_topic"></a>

The following code example shows how to use describe-virtual-gateways.

AWS CLI
To list virtual private gateways
The following describe-virtual-gateways example lists virtual private gateways owned by your AWS account.

```
aws directconnect describe-virtual-gateways
```
Output:

```
{
    "virtualGateways": [
        {
            "virtualGatewayId": "vgw-aba37db6",
            "virtualGatewayState": "available"
        }
    ]
}
```
For more information, see [Direct Connect virtual private gateway associations](https://docs.aws.amazon.com/directconnect/latest/UserGuide/virtualgateways.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DescribeVirtualGateways](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/describe-virtual-gateways.html) in *AWS CLI Command Reference*.

## describe-virtual-interfaces

<a name="direct-connect_DescribeVirtualInterfaces_cli_topic"></a>

The following code example shows how to use describe-virtual-interfaces.

AWS CLI
To list all virtual interfaces
The following describe-virtual-interfaces example lists the information about all virtual interfaces associated with your AWS account.

```
aws directconnect describe-virtual-interfaces \
    --connection-id {{dxcon-ffjrkx17}}
```
Output:
