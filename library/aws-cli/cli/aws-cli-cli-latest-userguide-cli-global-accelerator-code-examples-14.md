---
title: "Global Accelerator examples using AWS CLI: provision-byoip-cidr"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_global-accelerator_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Global Accelerator examples using AWS CLI: provision-byoip-cidr."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-global-accelerator-code-examples-15.md
---

# Global Accelerator examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_global-accelerator_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Global Accelerator examples using AWS CLI: provision-byoip-cidr.

## provision-byoip-cidr

<a name="global-accelerator_ProvisionByoipCidr_cli_topic"></a>

The following code example shows how to use provision-byoip-cidr.

AWS CLI
To provision an address range
The following provision-byoip-cidr example provisions the specified address range to use with your AWS resources.

```
aws globalaccelerator provision-byoip-cidr \
    --cidr {{192.0.2.250/24}} \
    --cidr-authorization-context Message="$text_message",Signature="$signed_message"
```
Output:

```
{
    "ByoipCidr": {
        "Cidr": "192.0.2.250/24",
        "State": "PENDING_PROVISIONING"
    }
}
```
For more information, see [Bring your own IP address in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/using-byoip.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [ProvisionByoipCidr](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/provision-byoip-cidr.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="global-accelerator_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag an accelerator
The following tag-resource example adds tags Name and Project to an accelerator, along with corresponding values for each.

```
aws globalaccelerator tag-resource \
    --resource-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tags Key="Name",Value="Example Name" Key="Project",Value="Example Project"
```
This command produces no output.
For more information, see [Tagging in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/tagging-in-global-accelerator.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="global-accelerator_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from an accelerator
The following untag-resource example removes the tags Name and Project from an accelerator.

```
aws globalaccelerator untag-resource \
    --resource-arn {{arn:aws:globalaccelerator::123456789012:accelerator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tag-keys Key="Name" Key="Project"
```
This command produces no output.
For more information, see [Tagging in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/tagging-in-global-accelerator.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/untag-resource.html) in *AWS CLI Command Reference*.

## update-accelerator-attributes

<a name="global-accelerator_UpdateAcceleratorAttributes_cli_topic"></a>

The following code example shows how to use update-accelerator-attributes.

AWS CLI
To update an accelerator's attributes
The following update-accelerator-attributes example updates an accelerator to enable flow logs. You must specify the US-West-2 (Oregon) Region to create or update accelerator attributes.

```
aws globalaccelerator update-accelerator-attributes \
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
For more information, see [Accelerators in AWS Global Accelerator](https://docs.aws.amazon.com/global-accelerator/latest/dg/about-accelerators.html) in the *AWS Global Accelerator Developer Guide*.
+  For API details, see [UpdateAcceleratorAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/globalaccelerator/update-accelerator-attributes.html) in *AWS CLI Command Reference*.
