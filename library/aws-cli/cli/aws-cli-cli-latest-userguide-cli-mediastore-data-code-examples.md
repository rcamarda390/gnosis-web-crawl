---
title: "MediaStore Data Plane examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore-data_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaStore Data Plane examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediastore-data-code-examples-2.md
---

# MediaStore Data Plane examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore-data_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaStore Data Plane examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with MediaStore Data Plane.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## delete-object

<a name="mediastore-data_DeleteObject_cli_topic"></a>

The following code example shows how to use delete-object.

AWS CLI
To delete an object
The following delete-object example deletes the specified object.

```
aws mediastore-data delete-object \
    --endpoint-url=https://aaabbbcccdddee.data.mediastore.us-west-2.amazonaws.com \
    --path=/folder_name/README.md
```
This command produces no output.
+  For API details, see [DeleteObject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore-data/delete-object.html) in *AWS CLI Command Reference*.

## describe-object

<a name="mediastore-data_DescribeObject_cli_topic"></a>

The following code example shows how to use describe-object.

AWS CLI
To view the headers for an object
The following describe-object example displays the headers for an object at the specified path.

```
aws mediastore-data describe-object \
    --endpoint-url {{https://aaabbbcccdddee.data.mediastore.us-west-2.amazonaws.com}} \
    --path {{events/baseball/setup.jpg}}
```
Output:

```
{
    "LastModified": "Fri, 19 Jul 2019 21:50:31 GMT",
    "ContentType": "image/jpeg",
    "ContentLength": 3860266,
    "ETag": "2aa333bbcc8d8d22d777e999c88d4aa9eeeeee4dd89ff7f55555a555555da6d3"
}
```
+  For API details, see [DescribeObject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore-data/describe-object.html) in *AWS CLI Command Reference*.

## get-object

<a name="mediastore-data_GetObject_cli_topic"></a>

The following code example shows how to use get-object.

AWS CLI
Example 1: To download an entire object
The following get-object example downloads the specified object.

```
aws mediastore-data get-object \
    --endpoint-url {{https://aaabbbcccdddee.data.mediastore.us-west-2.amazonaws.com}} \
    --path {{events/baseball/setup.jpg}} {{setup.jpg}}
```
Output:

```
{
    "ContentType": "image/jpeg",
    "StatusCode": 200,
    "ETag": "2aa333bbcc8d8d22d777e999c88d4aa9eeeeee4dd89ff7f55555a555555da6d3",
    "ContentLength": 3860266,
    "LastModified": "Fri, 19 Jul 2019 21:50:31 GMT"
}
```
Example 2: To download part of an object
The following get-object example downloads the specified part of an object.

```
aws mediastore-data get-object \
    --endpoint-url {{https://aaabbbcccdddee.data.mediastore.us-west-2.amazonaws.com}} \
    --path {{events/baseball/setup.jpg}} {{setup.jpg}} \
    --range {{"bytes=0-100"}}
```
Output:

```
{
    "StatusCode": 206,
    "LastModified": "Fri, 19 Jul 2019 21:50:31 GMT",
    "ContentType": "image/jpeg",
    "ContentRange": "bytes 0-100/3860266",
    "ETag": "2aa333bbcc8d8d22d777e999c88d4aa9eeeeee4dd89ff7f55555a555555da6d3",
    "ContentLength": 101
}
```
+  For API details, see [GetObject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore-data/get-object.html) in *AWS CLI Command Reference*.
