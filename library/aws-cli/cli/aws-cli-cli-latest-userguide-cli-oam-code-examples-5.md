---
title: "CloudWatch Observability Access Monitor examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_oam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Observability Access Monitor examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-oam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-oam-code-examples-4.md
---

# CloudWatch Observability Access Monitor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_oam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Observability Access Monitor examples using AWS CLI: tag-resource.

## tag-resource

<a name="oam_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To assign one or more tags to the specified resource
The following tag-resource example tags a sink arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111.

```
aws oam tag-resource \
    --resource-arn {{arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tags {{team=Devops}}
```
This command produces no output.
For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/oam/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="oam_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove one or more tags from the specified resource.
The following untag-resource example removes a tag with the key team from sink arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111.

```
aws oam untag-resource \
    --resource-arn {{arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tag-keys {{team}}
```
This command produces no output.
For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/oam/untag-resource.html) in *AWS CLI Command Reference*.

## update-link

<a name="oam_UpdateLink_cli_topic"></a>

The following code example shows how to use update-link.

AWS CLI
To change what types of data are shared from a source account to its linked monitoring account sink
The following update-link example updates the link arn:aws:oam:us-west-2:123456789111:link/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222 with resource types AWS::CloudWatch::Metric and AWS::Logs::LogGroup.

```
aws oam update-link \
    --identifier {{arn:aws:oam:us-west-2:123456789111:link/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --resource-types {{"AWS::CloudWatch::Metric"}} {{"AWS::Logs::LogGroup"}}
```
Output:

```
{
    "Arn": "arn:aws:oam:us-west-2:123456789111:link/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "Label": "sourceAccount",
    "LabelTemplate": "sourceAccount",
    "ResourceTypes": [
        "AWS::CloudWatch::Metric",
        "AWS::Logs::LogGroup"
    ],
    "SinkArn": "arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Tags": {}
}
```
For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [UpdateLink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/oam/update-link.html) in *AWS CLI Command Reference*.
