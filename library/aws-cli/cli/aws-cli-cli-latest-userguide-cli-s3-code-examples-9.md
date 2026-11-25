---
title: "Amazon S3 examples using AWS CLI: delete-object-tagging"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: delete-object-tagging."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-10.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: delete-object-tagging.

## delete-object-tagging

<a name="s3_DeleteObjectTagging_cli_topic"></a>

The following code example shows how to use delete-object-tagging.

AWS CLI
To delete the tag sets of an object
The following delete-object-tagging example deletes the tag with the specified key from the object doc1.rtf.

```
aws s3api delete-object-tagging \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{doc1.rtf}}
```
This command produces no output.
For more information, see [Tagging your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteObjectTagging](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-object-tagging.html) in *AWS CLI Command Reference*.

## delete-object

<a name="s3_DeleteObject_cli_topic"></a>

The following code example shows how to use delete-object.

AWS CLI
To delete an object
The following delete-object example deletes an object named test.txt from a bucket named amzn-s3-demo-bucket.

```
aws s3api delete-object \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{test.txt}}
```
If bucket versioning is enabled, the output contains the version ID of the delete marker.
Output:

```
{
    "VersionId": "9_gKg5vG56F.TTEUdwkxGpJ3tNDlWlGq",
    "DeleteMarker": true
}
```
For more information, see [Deleting a single object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-objects.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteObject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-object.html) in *AWS CLI Command Reference*.

## delete-objects

<a name="s3_DeleteObjects_cli_topic"></a>

The following code example shows how to use delete-objects.

AWS CLI
To delete an object by using a JSON file
The following delete-objects example deletes an object from a bucket named amzn-s3-demo-bucket.

```
aws s3api delete-objects \
    --bucket {{amzn-s3-demo-bucket}} \
    --delete {{file://delete.json}}
```
The file delete.json is a JSON document in the current directory that specifies the object to delete.
Contents of delete.json:

```
{
    "Objects": [
        {
            "Key": "test1.txt"
        }
    ],
    "Quiet": false
}
```
Output:

```
{
    "Deleted": [
        {
            "DeleteMarkerVersionId": "mYAT5Mc6F7aeUL8SS7FAAqUPO1koHwzU",
            "Key": "test1.txt",
            "DeleteMarker": true
        }
    ]
}
```
For more information, see [Deleting multiple objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-multiple-objects.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeleteObjects](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-objects.html) in *AWS CLI Command Reference*.

## delete-public-access-block

<a name="s3_DeletePublicAccessBlock_cli_topic"></a>

The following code example shows how to use delete-public-access-block.

AWS CLI
To delete the block public access configuration for a bucket
The following delete-public-access-block example removes the block public access configuration on the specified bucket.

```
aws s3api delete-public-access-block \
    --bucket {{amzn-s3-demo-bucket}}
```
This command produces no output.
For more information, see [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) in the *Amazon S3 User Guide*.
+  For API details, see [DeletePublicAccessBlock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-public-access-block.html) in *AWS CLI Command Reference*.
