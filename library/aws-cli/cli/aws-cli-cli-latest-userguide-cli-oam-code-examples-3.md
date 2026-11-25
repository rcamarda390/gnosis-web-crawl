---
title: "CloudWatch Observability Access Monitor examples using AWS CLI: get-sink"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_oam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Observability Access Monitor examples using AWS CLI: get-sink."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-oam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-oam-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-oam-code-examples-4.md
---

# CloudWatch Observability Access Monitor examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_oam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Observability Access Monitor examples using AWS CLI: get-sink.

## get-sink

<a name="oam_GetSink_cli_topic"></a>

The following code example shows how to use get-sink.

AWS CLI
To return complete information about one monitoring account sink
The following get-sink example returns complete information about a monitoring account sink.

```
aws oam get-sink \
    --identifier {{arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "Arn": "arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Name": "DemoSink",
    "Tags": {}
}
```
For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetSink](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/oam/get-sink.html) in *AWS CLI Command Reference*.

## list-attached-links

<a name="oam_ListAttachedLinks_cli_topic"></a>

The following code example shows how to use list-attached-links.

AWS CLI
To return a list of source account links that are linked to this monitoring account sink
The following list-attached-links example returns a list of source account links that are linked to this monitoring account sink.

```
aws oam list-attached-links \
    --sink-identifier {{arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "Items": [{
        "Label": "Monitoring account",
        "LinkArn": "arn:aws:oam:us-west-2:123456789111:link/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "ResourceTypes": [
            "AWS::ApplicationInsights::Application",
            "AWS::Logs::LogGroup",
            "AWS::CloudWatch::Metric",
            "AWS::XRay::Trace"
        ]
    }]
}
```
For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [ListAttachedLinks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/oam/list-attached-links.html) in *AWS CLI Command Reference*.

## list-links

<a name="oam_ListLinks_cli_topic"></a>

The following code example shows how to use list-links.

AWS CLI
To return a list of links for one monitoring account sink
The following list-links example returns a list of links for one monitoring account sink. Run this operation in a source account to return a list of links to monitoring account sinks that this source account has.

```
aws oam list-links
```
Output:

```
{
    "Items": [{
        "Arn": "arn:aws:oam:us-west-2:123456789111:link/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Label": "sourceAccount",
        "ResourceTypes": [
            "AWS::CloudWatch::Metric"
        ],
        "SinkArn": "arn:aws:oam:us-west-2:123456789012:sink/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    }]
}
```
For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [ListLinks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/oam/list-links.html) in *AWS CLI Command Reference*.
