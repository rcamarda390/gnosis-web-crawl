---
title: "Global Accelerator examples using AWS CLI: update-accelerator"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_global-accelerator_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Global Accelerator examples using AWS CLI: update-accelerator."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples-16.md
---

# Global Accelerator examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_global-accelerator_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Global Accelerator examples using AWS CLI: update-accelerator.

## update-accelerator

<a name="global-accelerator_UpdateAccelerator_cli_topic"></a>

The following code example shows how to use update-accelerator.

AWS CLI
To update an accelerator
The following update-accelerator example modifies an accelerator to change the accelerator name to ExampleAcceleratorNew. You must specify the US-West-2 (Oregon) Region to create or update accelerators.

```
aws globalaccelerator update-accelerator \
    --accelerator-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --name {{ExampleAcceleratorNew}}
```
Output:

```
{
    "Accelerator": {
        "AcceleratorArn": "arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "IpAddressType": "IPV4",
        "Name": "ExampleAcceleratorNew",
        "Enabled": true,
        "Status": "IN_PROGRESS",
        "IpSets": [
            {
                "IpAddresses": [
                    "192.0.2.250",
                    "198.51.100.52"
                ],
                "IpFamily": "IPv4"
            }
        ],
        "DnsName":"a1234567890abcdef.awsglobalaccelerator.com",
        "CreatedTime": 1232394847,
        "LastModifiedTime": 1232395654
    }
}
```
For more information, see [Accelerators in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-accelerators.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [UpdateAccelerator](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/update-accelerator.html) in *AWS CLI Command Reference*.

## update-custom-routing-accelerator-attributes

<a name="global-accelerator_UpdateCustomRoutingAcceleratorAttributes_cli_topic"></a>

The following code example shows how to use update-custom-routing-accelerator-attributes.

AWS CLI
To update a custom routing accelerator's attributes
The following update-custom-routing-accelerator-attributes example updates a custom routing accelerator to enable flow logs.

```
aws globalaccelerator update-custom-routing-accelerator-attributes \
    --accelerator-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --flow-logs-enabled \
    --flow-logs-s3-bucket {{flowlogs-abc}} \
    --flow-logs-s3-prefix {{bucketprefix-abc}}
```
Output:

```
{
    "AcceleratorAttributes": {
        "FlowLogsEnabled": true,
        "FlowLogsS3Bucket": "flowlogs-abc",
        "FlowLogsS3Prefix": "bucketprefix-abc"
    }
}
```
For more information, see [Custom routing accelerators in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-custom-routing-accelerators.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [UpdateCustomRoutingAcceleratorAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/update-custom-routing-accelerator-attributes.html) in *AWS CLI Command Reference*.
