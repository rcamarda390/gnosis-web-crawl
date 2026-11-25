---
title: "CloudWatch Observability Access Monitor examples using AWS CLI: delete-sink"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_oam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Observability Access Monitor examples using AWS CLI: delete-sink."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-oam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-oam-code-examples-3.md
---

# CloudWatch Observability Access Monitor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_oam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Observability Access Monitor examples using AWS CLI: delete-sink.

## delete-sink

<a name="oam_DeleteSink_cli_topic"></a>

The following code example shows how to use delete-sink.

AWS CLI
To delete a sink
The following delete-sink example deletes a sink. You must delete all links to a sink before you can delete that sink.

```
aws oam delete-sink \
    --identifier {{arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DeleteSink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/oam/delete-sink.html) in *AWS CLI Command Reference*.

## get-link

<a name="oam_GetLink_cli_topic"></a>

The following code example shows how to use get-link.

AWS CLI
To return complete information about one link
The following get-link example returns complete information about a link.

```
aws oam get-link \
    --identifier {{arn:aws:oam:us-west-2:123456789111:link/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "Arn": "arn:aws:oam:us-west-2:123456789111:link/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "Label": "sourceAccount",
    "LabelTemplate": "sourceAccount",
    "ResourceTypes": [
        "AWS::CloudWatch::Metric"
    ],
    "SinkArn": "arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Tags": {}
}
```
For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetLink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/oam/get-link.html) in *AWS CLI Command Reference*.

## get-sink-policy

<a name="oam_GetSinkPolicy_cli_topic"></a>

The following code example shows how to use get-sink-policy.

AWS CLI
To return the current sink policy attached to the sink
The following get-sink-policy example returns the current sink policy attached to the sink.

```
aws oam get-sink-policy \
    --sink-identifier {{arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "SinkArn": "arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "SinkId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789111:root\"},\"Action\":[\"oam:CreateLink\",\"oam:UpdateLink\"],\"Resource\":\"*\",\"Condition\":{\"ForAllValues:StringEquals\":{\"oam:ResourceTypes\":[\"AWS::Logs::LogGroup\",\"AWS::CloudWatch::Metric\",\"AWS::XRay::Trace\",\"AWS::ApplicationInsights::Application\"]}}}]}"
}
```
For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetSinkPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/oam/get-sink-policy.html) in *AWS CLI Command Reference*.
