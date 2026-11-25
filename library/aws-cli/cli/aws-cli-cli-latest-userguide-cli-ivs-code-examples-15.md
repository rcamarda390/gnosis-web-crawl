---
title: "Amazon IVS examples using AWS CLI: put-metadata"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon IVS examples using AWS CLI: put-metadata."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ivs-code-examples-16.md
---

# Amazon IVS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ivs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon IVS examples using AWS CLI: put-metadata.

## put-metadata

<a name="ivs_PutMetadata_cli_topic"></a>

The following code example shows how to use put-metadata.

AWS CLI
To insert metadata into the active stream for a specified channel
The following put-metadata example inserts the given metadata into the stream for the specified channel.

```
aws ivs put-metadata \
    --channel-arn {{arn:aws:ivs:us-west-2:123456789012:channel/abcdABCDefgh}} \
    --metadata '{{{"my": "metadata"}}}'
```
This command produces no output.
For more information, see [Create a Channel](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/getting-started-create-channel.html) in the *IVS Low-Latency User Guide*.
+  For API details, see [PutMetadata](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/put-metadata.html) in *AWS CLI Command Reference*.

## start-viewer-session-revocation

<a name="ivs_StartViewerSessionRevocation_cli_topic"></a>

The following code example shows how to use start-viewer-session-revocation.

AWS CLI
To revoke a viewer session for a given multiple channel-ARN and viewer-ID pair
The following start-viewer-session-revocation example starts the process of revoking the viewer session associated with a specified channel ARN and viewer ID, up to and including the specified session version number. If the version is not provided, it defaults to 0.

```
aws ivs start-viewer-session-revocation \
    --channel-arn {{arn:aws:ivs:us-west-2:123456789012:channel/abcdABCDefgh}} \
    --viewer-id {{abcdefg}} \
    --viewer-session-versions-less-than-or-equal-to {{1234567890}}
```
This command produces no output.
For more information, see [Setting Up Private Channels](https://docs.aws.amazon.com/ivs/latest/userguide/private-channels.html) in the *Amazon Interactive Video Service User Guide*.
+  For API details, see [StartViewerSessionRevocation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/start-viewer-session-revocation.html) in *AWS CLI Command Reference*.

## stop-stream

<a name="ivs_StopStream_cli_topic"></a>

The following code example shows how to use stop-stream.

AWS CLI
To stop a specified stream
The following stop-stream example stops the stream on the specified channel.

```
aws ivs stop-stream \
    --channel-arn {{arn:aws:ivs:us-west-2:123456789012:channel/abcdABCDefgh}}
```
This command produces no output.
For more information, see [Create a Channel](https://docs.aws.amazon.com/ivs/latest/LowLatencyUserGuide/getting-started-create-channel.html) in the *IVS Low-Latency User Guide*.
+  For API details, see [StopStream](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/stop-stream.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="ivs_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add or update tags for an AWS resource (for example: channel, stream key)
The following tag-resource example adds or updates tags for a specified resource ARN (Amazon Resource Name).

```
aws ivs tag-resource \
    --resource-arn {{arn:aws:ivs:us-west-2:123456789012:channel/abcdABCDefgh}} \
    --tags {{"tagkey1=tagvalue1, tagkey2=tagvalue2"}}
```
This command produces no output.
For more information, see [Best practices and strategies](https://docs.aws.amazon.com/tag-editor/latest/userguide/best-practices-and-strats.html) in the *Tagging AWS Resources and Tag Editor User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ivs/tag-resource.html) in *AWS CLI Command Reference*.
