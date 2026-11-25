---
title: "Amazon IVS Real-Time Streaming examples using AWS CLI: create-storage-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs-realtime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS Real-Time Streaming examples using AWS CLI: create-storage-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-realtime-code-examples-5.md
---

# Amazon IVS Real-Time Streaming examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs-realtime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS Real-Time Streaming examples using AWS CLI: create-storage-configuration.

## create-storage-configuration

<a name="ivs-realtime_CreateStorageConfiguration_cli_topic"></a>

The following code example shows how to use create-storage-configuration.

AWS CLI
To create a composition storage configuration
The following create-storage-configuration example creates a composition storage configuration with the specified properties.

```
aws ivs-realtime create-storage-configuration \
    --name {{"test-sc"}} \
    --s3 {{"bucketName=amzn-s3-demo-bucket"}}
```
Output:

```
{
    "storageConfiguration": {
        "arn": "arn:aws:ivs:us-west-2:123456789012:storage-configuration/ABabCDcdEFef",
        "name": "test-sc",
        "s3": {
            "bucketName": "amzn-s3-demo-bucket"
        },
        "tags": {}
    }
}
```
For more information, see [Enabling Multiple Hosts on an Amazon IVS Stream](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/multiple-hosts.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [CreateStorageConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/create-storage-configuration.html) in *AWS CLI Command Reference*.

## delete-encoder-configuration

<a name="ivs-realtime_DeleteEncoderConfiguration_cli_topic"></a>

The following code example shows how to use delete-encoder-configuration.

AWS CLI
To delete a composition encoder configuration
The following delete-encoder-configuration example deletes the composition encoder configuration specified by the given ARN (Amazon Resource Name).

```
aws ivs-realtime delete-encoder-configuration \
    --arn {{"arn:aws:ivs:us-west-2:123456789012:encoder-configuration/ABabCDcdEFef"}}
```
This command produces no output.
For more information, see [Enabling Multiple Hosts on an Amazon IVS Stream](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/multiple-hosts.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [DeleteEncoderConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/delete-encoder-configuration.html) in *AWS CLI Command Reference*.

## delete-ingest-configuration

<a name="ivs-realtime_DeleteIngestConfiguration_cli_topic"></a>

The following code example shows how to use delete-ingest-configuration.

AWS CLI
Example 1: To delete an inactive ingest configuration
The following delete-ingest-configuration example deletes the inactive ingest configuration for a specified ingest-configuration ARN (Amazon Resource Name).

```
aws ivs-realtime delete-ingest-configuration \
    --arn {{arn:aws:ivs:us-west-2:123456789012:ingest-configuration/AbCdEfGh1234}}
```
This command produces no output.
For more information, see [IVS Stream Ingest \| Real-Time Streaming](https://docs.aws.amazon.com/ivs/latest/RealTimeUserGuide/rt-stream-ingest.html) in the *Amazon Interactive Video Service User Guide*.
Example 2: To force delete an active ingest configuration
The following delete-ingest-configuration example forces deletion of the active ingest configuration for a specified ingest-configuration ARN (Amazon Resource Name).

```
aws ivs-realtime delete-ingest-configuration \
    --arn {{arn:aws:ivs:us-west-2:123456789012:ingest-configuration/AbCdEfGh1234}} \
    --force
```
This command produces no output.
For more information, see [IVS Stream Ingest \| Real-Time Streaming](https://docs.aws.amazon.com/ivs/latest/RealTimeUserGuide/rt-stream-ingest.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [DeleteIngestConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs-realtime/delete-ingest-configuration.html) in *AWS CLI Command Reference*.
