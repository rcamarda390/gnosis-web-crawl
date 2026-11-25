---
title: "X-Ray examples using AWS CLI: get-trace-summaries"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_xray_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use X-Ray examples using AWS CLI: get-trace-summaries."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-xray-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-xray-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-xray-code-examples-8.md
---

# X-Ray examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_xray_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use X-Ray examples using AWS CLI: get-trace-summaries.

## get-trace-summaries

<a name="xray_GetTraceSummaries_cli_topic"></a>

The following code example shows how to use get-trace-summaries.

AWS CLI
To get a trace summary
The following get-trace-summaries example retrieves IDs and metadata for traces available within a specified time frame.

```
aws xray get-trace-summaries \
    --start-time {{1568835392.0}} \
    --end-time {{1568835446.0}}
```
Output:

```
{
    "TraceSummaries": [
        {
            "Http": {
                "HttpURL": "http://scorekeep-env-1.123456789.us-west-2.elasticbeanstalk.com/api/move/VSAE93HF/GSSD2NTB/DP0PCC09"
            }
        },
        {
            "Http": {
                "HttpURL": "http://scorekeep-env-1.123456789.us-west-2.elasticbeanstalk.com/api/move/GCQ2B35P/FREELDFT/4LRE643M"
            }
        },
        {
            "Http": {
                "HttpURL": "http://scorekeep-env-1.123456789.us-west-2.elasticbeanstalk.com/api/game/VSAE93HF/GSSD2NTB/starttime/1568835513"
            }
        },
        {
            "Http": {
                "HttpURL": "http://scorekeep-env-1.123456789.us-west-2.elasticbeanstalk.com/api/move/4MQNA5NN/L99KK2RF/null"
            }
        }
    ]
}
```
For more information, see [Using the AWS X-Ray API with the AWS CLI](https://docs.aws.amazon.com/xray/latest/devguide/xray-api-tutorial.html) in the *AWS X-Ray Developer Guide*.
+  For API details, see [GetTraceSummaries](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/xray/get-trace-summaries.html) in *AWS CLI Command Reference*.

## put-encryption-config

<a name="xray_PutEncryptionConfig_cli_topic"></a>

The following code example shows how to use put-encryption-config.

AWS CLI
To update the encryption configuration
The following put-encryption-config example updates the encryption configuration for AWS X-Ray data to use the default AWS managed KMS key aws/xray.

```
aws xray put-encryption-config \
    --type {{KMS}} \
    --key-id {{alias/aws/xray}}
```
Output:

```
{
    "EncryptionConfig": {
        "KeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "Status": "UPDATING",
        "Type": "KMS"
    }
}
```
For more information, see [Configuring Sampling, Groups, and Encryption Settings with the AWS X-Ray API](https://docs.aws.amazon.com/en_pv/xray/latest/devguide/xray-api-configuration.html) in the *AWS X-Ray Developer Guide*.
+  For API details, see [PutEncryptionConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/xray/put-encryption-config.html) in *AWS CLI Command Reference*.

## put-trace-segments

<a name="xray_PutTraceSegments_cli_topic"></a>

The following code example shows how to use put-trace-segments.

AWS CLI
To upload a segment
The following put-trace-segments example uploads segment documents to AWS X-Ray. The segment document is consumed as a list of JSON segment documents.

```
aws xray put-trace-segments \
    --trace-segment-documents "{\"id\":\"20312a0e2b8809f4\",\"name\":\"DynamoDB\",\"trace_id\":\"1-5832862d-a43aafded3334a971fe312db\",\"start_time\":1.479706157195E9,\"end_time\":1.479706157202E9,\"parent_id\":\"79736b962fe3239e\",\"http\":{\"response\":{\"content_length\":60,\"status\":200}},\"inferred\":true,\"aws\":{\"consistent_read\":false,\"table_name\":\"scorekeep-session-xray\",\"operation\":\"GetItem\",\"request_id\":\"SCAU23OM6M8FO38UASGC7785ARVV4KQNSO5AEMVJF66Q9ASUAAJG\",\"resource_names\":[\"scorekeep-session-xray\"]},\"origin\":\"AWS::DynamoDB::Table\"}"
```
Output:

```
{
    "UnprocessedTraceSegments": []
}
```
For more information, see [Sending Trace Data to AWS X-Ray](https://docs.aws.amazon.com/en_pv/xray/latest/devguide/xray-api-sendingdata.html#xray-api-segments) in the *AWS X-Ray Developer Guide*.
+  For API details, see [PutTraceSegments](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/xray/put-trace-segments.html) in *AWS CLI Command Reference*.
