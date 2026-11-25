---
title: "Using Amazon Glacier in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-glacier.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using Amazon Glacier in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-glacier-2.md
---

# Using Amazon Glacier in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-glacier.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Amazon Glacier in the AWS CLI.

| An introduction to Amazon Glacier |
| --- |
|  [AWS Videos](https://www.youtube.com/watch?v=EKaJENJqD8E)  |

This topic shows examples of AWS CLI commands that perform common tasks for Amazon Glacier. The examples demonstrate how to use the AWS CLI to upload a large file to Amazon Glacier by splitting it into smaller parts and uploading them from the command line.

You can access Amazon Glacier features using the AWS Command Line Interface (AWS CLI). To list the AWS CLI commands for Amazon Glacier, use the following command.

```
aws glacier help
```

Note
For command reference and additional examples, see [aws glacier](https://docs.aws.amazon.com/cli/latest/reference/glacier/index.html) in the *AWS CLI Command Reference*.

Topics
+ Prerequisites
+ Create an Amazon Glacier vault
+ Prepare a file for uploading
+ Initiate a multipart upload and upload files
+ Complete the upload
+ Resources

## Prerequisites

<a name="cli-services-glacier-prereqs"></a>

To run the glacier commands, you need to:
+ Install and configure the AWS CLI. For more information, see [Installing or updating to the latest version of the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md) and [Authentication and access credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-authentication.md).
+ This tutorial uses several command line tools that typically come preinstalled on Unix-like operating systems, including Linux and macOS. Windows users can use the same tools by installing [Cygwin](https://www.cygwin.com/) and running the commands from the Cygwin terminal. We note Windows native commands and utilities that perform the same functions where available.

## Create an Amazon Glacier vault

<a name="cli-services-glacier-vault"></a>

Create a vault with the [create-vault](https://docs.aws.amazon.com/cli/latest/reference/glacier/create-vault.html) command.

```
$ aws glacier create-vault --account-id - --vault-name {{myvault}}
{
    "location": "/123456789012/vaults/{{myvault}}"
}
```

Note
All Amazon Glacier commands require an account ID parameter. Use the hyphen character (--account-id -) to use the current account.

## Prepare a file for uploading

<a name="cli-services-glacier-prep"></a>

Create a file for the test upload. The following commands create a file named {{largefile}} that contains exactly 3 MiB of random data.

Linux or macOS

```
$ dd if=/dev/urandom of={{largefile}} bs=3145728 count=1
1+0 records in
1+0 records out
3145728 bytes (3.1 MB) copied, 0.205813 s, 15.3 MB/s
```

dd is a utility that copies a number of bytes from an input file to an output file. The previous example uses the system device file /dev/urandom as a source of random data. fsutil performs a similar function in Windows.

Windows

```
C:\> fsutil file createnew {{largefile}} 3145728
File C:\temp\largefile is created
```

Next, split the file into 1 MiB (1,048,576 byte) chunks using a file splitter.

```
$ split -b 1048576 --verbose {{largefile}} chunk
creating file `chunkaa'
creating file `chunkab'
creating file `chunkac'
```
