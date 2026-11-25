---
title: "Using high-level (s3) commands in the AWS CLI: s3 ls examples"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using high-level (s3) commands in the AWS CLI: s3 ls examples."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands-4.md
---

# Using high-level (s3) commands in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using high-level (s3) commands in the AWS CLI: s3 ls examples.

## s3 ls examples

<a name="using-s3-commands-managing-objects-list-examples"></a>

The following example lists all of your Amazon S3 buckets.

```
$ aws s3 ls
2018-12-11 17:08:50 amzn-s3-demo-bucket1
2018-12-14 14:55:44 amzn-s3-demo-bucket2
```

The following command lists all objects and prefixes in a bucket. In this example output, the prefix example/ has one file named MyFile1.txt.

```
$ aws s3 ls {{s3://amzn-s3-demo-bucket}}
                           PRE example/
2018-12-04 19:05:48          3 MyFile1.txt
```

You can filter the output to a specific prefix by including it in the command. The following command lists the objects in {{bucket-name/example/}} (that is, objects in {{bucket-name}} filtered by the prefix {{example/}}).

```
$ aws s3 ls {{s3://amzn-s3-demo-bucket/example/}}
2018-12-06 18:59:32          3 MyFile1.txt
```

To display only the buckets and objects in a specific region, use the --region options

```
$ aws s3 ls {{--region us-east-2}}
2018-12-06 18:59:32          3 MyFile1.txt
```

If you have a large list of buckets and objects, you can paginated the results using the --max-items or --page-size options. The --max-items option limits how many total buckets and objects are returned in a call and the --page-size option limits how many of those are listed on a page.

```
$ aws s3 ls {{--max-items 100 --page-size 10}}
```

For more information on pagination, see [How to use the --page-size parameter](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-pagination.md) and [How to use the --max-items parameter](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-pagination.md).

## Delete buckets

<a name="using-s3-commands-delete-buckets"></a>

To delete a bucket, use the [s3 rb](https://docs.aws.amazon.com/cli/latest/reference/s3/rb.html) command.

Syntax

```
$ aws s3 rb <target> [--options]
```

### s3 rb examples
<a name="using-s3-commands-removing-buckets-examples"></a>

The following example removes the s3://amzn-s3-demo-bucket bucket.

```
$ aws s3 rb {{s3://amzn-s3-demo-bucket}}
```

By default, the bucket must be empty for the operation to succeed. To remove a bucket that's not empty, you need to include the --force option. If you're using a versioned bucket that contains previously deleted—but retained—objects, this command does *not* allow you to remove the bucket. You must first remove all of the content.

The following example deletes all objects and prefixes in the bucket, and then deletes the bucket.

```
$ aws s3 rb {{s3://amzn-s3-demo-bucket}} --force
```

## Delete objects

<a name="using-s3-commands-delete-objects"></a>

To delete objects in a bucket or your local directory, use the [s3 rm](https://docs.aws.amazon.com/cli/latest/reference/s3/rm.html) command.

Syntax

```
$ aws s3 rm  <target> [--options]
```

For a few common options to use with this command, and examples, see Frequently used options for s3 commands. For a complete list of options, see [s3 rm](https://docs.aws.amazon.com/cli/latest/reference/s3/rm.html) in the *AWS CLI Command Reference*.

### s3 rm examples
<a name="using-s3-commands-delete-objects-examples"></a>

The following example deletes filename.txt from s3://amzn-s3-demo-bucket/example.

```
$ aws s3 rm s3://amzn-s3-demo-bucket/example/filename.txt
```

The following example deletes all objects from s3://amzn-s3-demo-bucket/example using the --recursive option.

```
$ aws s3 rm s3://amzn-s3-demo-bucket/example --recursive
```
