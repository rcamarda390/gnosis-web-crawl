---
title: "Using high-level (s3) commands in the AWS CLI: Frequently used options for s3 commands (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using high-level (s3) commands in the AWS CLI: Frequently used options for s3 commands (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-s3-commands-9.md
---

# Using high-level (s3) commands in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using high-level (s3) commands in the AWS CLI: Frequently used options for s3 commands (cont. 2).

## Frequently used options for s3 commands (cont. 2)

```
--grants {{Permission}}={{Grantee_Type}}={{Grantee_ID}}
         [{{Permission}}={{Grantee_Type}}={{Grantee_ID}} ...]
```
Each value contains the following elements:
+ {{Permission}} – Specifies the granted permissions. Can be set to read, readacl, writeacl, or full.
+ {{Grantee\_Type}} – Specifies how to identify the grantee. Can be set to uri, emailaddress, or id.
+ {{Grantee\_ID}} – Specifies the grantee based on {{Grantee\_Type}}.
  + uri – The group's URI. For more information, see [Who is a grantee?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ACLOverview.html#SpecifyingGrantee)
  + emailaddress – The account's email address.
  + id – The account's canonical ID.
For more information about Amazon S3 access control, see [Access control](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingAuthAccess.html).
The following example copies an object into a bucket. It grants read permissions on the object to everyone, and full permissions (read, readacl, and writeacl) to the account associated with user@example.com.

```
$ aws s3 cp file.txt s3://amzn-s3-demo-bucket/ --grants {{read=uri=http://acs.amazonaws.com/groups/global/AllUsers full=emailaddress=user@example.com}}
```
You can also specify a nondefault storage class (REDUCED_REDUNDANCY or STANDARD_IA) for objects that you upload to Amazon S3. To do this, use the --storage-class option.

```
$ aws s3 cp file.txt s3://amzn-s3-demo-bucket/ {{--storage-class REDUCED_REDUNDANCY}}
```

no-overwrite
The s3 cp, s3 mv, and s3 sync commands include a --no-overwrite option that you can use to prevent overwriting objects that already exist at the destination.
The following example copies an object from a bucket to the local directory only if it does not already exist in the local directory.

## Frequently used options for s3 commands (cont. 3)

```
$ aws s3 cp --no-overwrite s3://amzn-s3-demo-bucket/file.txt file.txt
```
The following example recursively copies files from a local directory to a bucket. It will only copy files that do not already exist in the bucket.

```
$ aws s3 cp --recursive --no-overwrite /path/to/demo-files/ s3://amzn-s3-demo-bucket/demo-files/
```
The following example moves an object from a local directory to a bucket only if it does not already exist in the bucket destination location.

```
$ aws s3 mv --no-overwrite file.txt s3://amzn-s3-demo-bucket/file.txt
```
The following example syncs files from a local directory to a bucket. It will only sync files that do not already exist in the destination bucket.

```
$ aws s3 sync --no-overwrite /path/to/demo-files/ s3://amzn-s3-demo-bucket/demo-files/
```

recursive
When you use this option, the command is performed on all files or objects under the specified directory or prefix. The following example deletes s3://amzn-s3-demo-bucket/path and all of its contents.

```
$ aws s3 rm s3://amzn-s3-demo-bucket/path --recursive
```
