---
title: "AWS Config examples using AWS CLI: subscribe"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Config examples using AWS CLI: subscribe."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-12.md
---

# AWS Config examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Config examples using AWS CLI: subscribe.

## subscribe

<a name="config-service_Subscribe_cli_topic"></a>

The following code example shows how to use subscribe.

AWS CLI
To subscribe to AWS Config
The following subscribe example creates the default delivery channel and configuration recorder. The command also specifies the Amazon S3 bucket and Amazon SNS topic to which AWS Config will deliver configuration information.

```
aws configservice subscribe \
    --s3-bucket {{amzn-s3-demo-bucket}} \
    --sns-topic {{arn:aws:sns:us-west-2:123456789012:config-topic}} \
    --iam-role {{arn:aws:iam::123456789012:role/ConfigRole-A1B2C3D4E5F6}}
```
Output:

```
Using existing S3 bucket: amzn-s3-demo-bucket
Using existing SNS topic: arn:aws:sns:us-west-2:123456789012:config-topic
Subscribe succeeded:

Configuration Recorders: [
    {
        "recordingGroup": {
            "allSupported": true,
            "resourceTypes": [],
            "includeGlobalResourceTypes": false
        },
        "roleARN": "arn:aws:iam::123456789012:role/ConfigRole-A1B2C3D4E5F6",
        "name": "default"
    }
]

Delivery Channels: [
    {
        "snsTopicARN": "arn:aws:sns:us-west-2:123456789012:config-topic",
        "name": "default",
        "s3BucketName": "amzn-s3-demo-bucket"
    }
]
```
For more information, see [Setting Up AWS Config with the AWS CLI](https://docs.aws.amazon.com/config/latest/developerguide/gs-cli.html) in the *AWS Config Developer Guide*.
+  For API details, see [Subscribe](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/subscribe.html) in *AWS CLI Command Reference*.
