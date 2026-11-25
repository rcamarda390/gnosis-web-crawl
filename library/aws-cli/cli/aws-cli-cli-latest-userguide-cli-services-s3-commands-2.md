---
title: "Using high-level (s3) commands in the AWS CLI: File properties and tags in multipart copies"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using high-level (s3) commands in the AWS CLI: File properties and tags in multipart copies."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands-3.md
---

# Using high-level (s3) commands in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using high-level (s3) commands in the AWS CLI: File properties and tags in multipart copies.

## File properties and tags in multipart copies

<a name="using-s3-commands-before-tags"></a>

When you use the AWS CLI version 1 version of commands in the aws s3 namespace to copy a file from one Amazon S3 bucket location to another Amazon S3 bucket location, and that operation uses [multipart copy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CopyingObjctsMPUapi.html), no file properties from the source object are copied to the destination object.

By default, the AWS CLI version 2 commands in the s3 namespace that perform multipart copies transfers all tags and the following set of properties from the source to the destination copy: content-type, content-language, content-encoding, content-disposition, cache-control, expires, and metadata.

This can result in additional AWS API calls to the Amazon S3 endpoint that would not have been made if you used AWS CLI version 1. These can include: HeadObject, GetObjectTagging, and PutObjectTagging.

If you need to change this default behavior in AWS CLI version 2 commands, use the --copy-props parameter to specify one of the following options:
+ default – The default value. Specifies that the copy includes all tags attached to the source object and the properties encompassed by the --metadata-directive parameter used for non-multipart copies: content-type, content-language, content-encoding, content-disposition, cache-control, expires, and metadata.
+ metadata-directive – Specifies that the copy includes only the properties that are encompassed by the --metadata-directive parameter used for non-multipart copies. It doesn't copy any tags.
+ none – Specifies that the copy includes none of the properties from the source object.

## Create a bucket

<a name="using-s3-commands-managing-buckets-creating"></a>

Use the [s3 mb](https://docs.aws.amazon.com/cli/latest/reference/s3/mb.html) command to make a bucket. Bucket names must be *globally* unique (unique across all of Amazon S3) and should be DNS compliant.

Bucket names can contain lowercase letters, numbers, hyphens, and periods. Bucket names can start and end only with a letter or number, and cannot contain a period next to a hyphen or another period.

Syntax

```
$ aws s3 mb <target> [--options]
```

### s3 mb examples
<a name="using-s3-commands-managing-buckets-creating-examples"></a>

The following example creates the s3://amzn-s3-demo-bucket bucket.

```
$ aws s3 mb s3://{{amzn-s3-demo-bucket}}
```

## List buckets and objects

<a name="using-s3-commands-listing-buckets"></a>

To list your buckets, folders, or objects, use the [s3 ls](https://docs.aws.amazon.com/cli/latest/reference/s3/ls.html) command. Using the command without a target or options lists all buckets.

Syntax

```
$ aws s3 ls <target> [--options]
```

For a few common options to use with this command, and examples, see Frequently used options for s3 commands. For a complete list of available options, see [s3 ls](https://docs.aws.amazon.com/cli/latest/reference/s3/ls.html) in the *AWS CLI Command Reference*.
