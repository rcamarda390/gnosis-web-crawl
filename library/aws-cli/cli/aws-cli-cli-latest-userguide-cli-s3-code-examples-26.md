---
title: "Amazon S3 examples using AWS CLI: ls (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: ls (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-25.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-27.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: ls (cont. 1).

## ls (cont. 1)

```
2013-09-02 21:37:53         10 a.txt
2013-09-02 21:37:53    2863288 foo.zip
2013-09-02 21:32:57         23 foo/bar/.baz/a
2013-09-02 21:32:58         41 foo/bar/.baz/b
2013-09-02 21:32:57        281 foo/bar/.baz/c
2013-09-02 21:32:57         73 foo/bar/.baz/d
2013-09-02 21:32:57        452 foo/bar/.baz/e
2013-09-02 21:32:57        896 foo/bar/.baz/hooks/bar
2013-09-02 21:32:57        189 foo/bar/.baz/hooks/foo
2013-09-02 21:32:57        398 z.txt
```
Example 5: To summarize all prefixes and objects in a bucket
The following ls example runs the same command as the previous example with the --human-readable and --summarize options. --human-readable displays file size in Bytes/MiB/KiB/GiB/TiB/PiB/EiB. --summarize displays the total number of objects and total size at the end of the result listing.

```
aws s3 ls {{s3://amzn-s3-demo-bucket}} \
    --recursive \
    --human-readable \
    --summarize
```
Output:

```
2013-09-02 21:37:53   10 Bytes a.txt
2013-09-02 21:37:53  2.9 MiB foo.zip
2013-09-02 21:32:57   23 Bytes foo/bar/.baz/a
2013-09-02 21:32:58   41 Bytes foo/bar/.baz/b
2013-09-02 21:32:57  281 Bytes foo/bar/.baz/c
2013-09-02 21:32:57   73 Bytes foo/bar/.baz/d
2013-09-02 21:32:57  452 Bytes foo/bar/.baz/e
2013-09-02 21:32:57  896 Bytes foo/bar/.baz/hooks/bar
2013-09-02 21:32:57  189 Bytes foo/bar/.baz/hooks/foo
2013-09-02 21:32:57  398 Bytes z.txt

Total Objects: 10
   Total Size: 2.9 MiB
```
Example 6: To list objects in an S3 access point
The following ls example lists objects from access point (myaccesspoint).

```
aws s3 ls {{s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/}}
```
Output:

## ls (cont. 2)

```
                           PRE somePrefix/
2013-07-25 17:06:27         88 test.txt
```
For more information, see [Using high-level (s3) commands in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md) in the *AWS CLI User Guide*.
+  For API details, see [Ls](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/ls.html) in *AWS CLI Command Reference*.

## mb

<a name="s3_Mb_cli_topic"></a>

The following code example shows how to use mb.

AWS CLI
Example 1: To create a bucket
The following mb example creates a bucket. In this example, the user makes the bucket amzn-s3-demo-bucket. The bucket is created in the region specified in the user's configuration file.

```
aws s3 mb {{s3://amzn-s3-demo-bucket}}
```
Output:

```
make_bucket: s3://amzn-s3-demo-bucket
```
Example 2: To create a bucket in the specified region
The following mb example creates a bucket in a region specified by the --region parameter. In this example, the user makes the bucket amzn-s3-demo-bucket in the region us-west-2.

```
aws s3 mb {{s3://amzn-s3-demo-bucket}} \
    --region {{us-west-2}}
```
Output:

```
make_bucket: s3://amzn-s3-demo-bucket
```
Example 3: To create a bucket with specified tags
The following mb example creates a bucket with specified tags using the --tags parameter. In this example, the user makes the bucket amzn-s3-demo-bucket with two tags with keys Key1 and Key2, respectively.

```
aws s3 mb {{s3://amzn-s3-demo-bucket}} \
    --tags {{Key1}} {{Value1}} \
    --tags {{Key2}} {{Value2}}
```
Output:

```
make_bucket: s3://amzn-s3-demo-bucket
```
For more information, see [Using high-level (s3) commands in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md) in the *AWS CLI User Guide*.
+  For API details, see [Mb](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/mb.html) in *AWS CLI Command Reference*.
