---
title: "Firehose examples using AWS CLI: put-record"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_firehose_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Firehose examples using AWS CLI: put-record."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-firehose-code-examples.md
---

# Firehose examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_firehose_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Firehose examples using AWS CLI: put-record.

## put-record

<a name="firehose_PutRecord_cli_topic"></a>

The following code example shows how to use put-record.

AWS CLI
To write a record to a stream
The following put-record example writes data to a stream. The data is encoded in Base64 format.

```
aws firehose put-record \
    --delivery-stream-name {{my-stream}} \
    --record '{{{"Data":"SGVsbG8gd29ybGQ="}}}'
```
Output:

```
{
    "RecordId": "RjB5K/nnoGFHqwTsZlNd/TTqvjE8V5dsyXZTQn2JXrdpMTOwssyEb6nfC8fwf1whhwnItt4mvrn+gsqeK5jB7QjuLg283+Ps4Sz/j1Xujv31iDhnPdaLw4BOyM9Amv7PcCuB2079RuM0NhoakbyUymlwY8yt20G8X2420wu1jlFafhci4erAt7QhDEvpwuK8N1uOQ1EuaKZWxQHDzcG6tk1E49IPeD9k",
    "Encrypted": false
}
```
For more information, see [Sending Data to an Amazon Kinesis Data Firehose Delivery Stream](https://docs.aws.amazon.com/firehose/latest/dev/basic-write.html) in the *Amazon Kinesis Data Firehose Developer Guide*.
+  For API details, see [PutRecord](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/firehose/put-record.html) in *AWS CLI Command Reference*.
