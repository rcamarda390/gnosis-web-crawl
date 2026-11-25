---
title: "Amazon S3 examples using AWS CLI: cp (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: cp (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-5.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: cp (cont. 3).

## cp (cont. 3)

```
aws s3 cp {{-}} {{s3://amzn-s3-demo-bucket/stream.txt}}
```
This command produces no output.
PowerShell may alter the encoding of or add a CRLF to piped input.
Example 12: To upload a local file stream that is larger than 50GB to S3
The following cp example uploads a 51GB local file stream from standard input to a specified bucket and key. The --expected-size option must be provided, or the upload may fail when it reaches the default part limit of 10,000.

```
aws s3 cp {{-}} {{s3://amzn-s3-demo-bucket/stream.txt}} \
    --expected-size {{54760833024}}
```
This command produces no output.
Example 13: To download an S3 object as a local file stream
The following cp example downloads an S3 object locally as a stream to standard output. Downloading as a stream is not currently compatible with the --recursive parameter.

```
aws s3 cp {{s3://amzn-s3-demo-bucket/stream.txt}} {{-}}
```
PowerShell may alter the encoding of or add a CRLF to piped or redirected output.
Example 14: To upload to an S3 access point
The following cp example uploads a single file (mydoc.txt) to the access point (myaccesspoint) at the key (mykey).

```
aws s3 cp {{mydoc.txt}} {{s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey}}
```
Output:

```
upload: mydoc.txt to s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey
```
Example 15: To download from an S3 access point
The following cp example downloads a single object (mykey) from the access point (myaccesspoint) to the local file (mydoc.txt).

```
aws s3 cp {{s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey}} {{mydoc.txt}}
```
Output:

## cp (cont. 4)

```
download: s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey to mydoc.txt
```
Example 16: To upload a file with tags
The following cp example uploads a single file (mydoc.txt) to a specified bucket and key while setting two tags on the object. Specify --tags once per tag, separating the key and value with a space. Tags are supported only when transferring from a local path to S3.

```
aws s3 cp {{mydoc.txt}} {{s3://amzn-s3-demo-bucket/mydoc.txt}} \
    --tags {{key1}} {{value1}} \
    --tags {{key2}} {{value2}}
```
Output:

```
upload: mydoc.txt to s3://amzn-s3-demo-bucket/mydoc.txt
```
For more information, see [Using high-level (s3) commands in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md) in the *AWS CLI User Guide*.
+  For API details, see [Cp](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/cp.html) in *AWS CLI Command Reference*.
