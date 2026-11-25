---
title: "MediaStore Data Plane examples using AWS CLI: list-items"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore-data_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaStore Data Plane examples using AWS CLI: list-items."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediastore-data-code-examples.md
---

# MediaStore Data Plane examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediastore-data_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaStore Data Plane examples using AWS CLI: list-items.

## list-items

<a name="mediastore-data_ListItems_cli_topic"></a>

The following code example shows how to use list-items.

AWS CLI
Example 1: To view a list of items (objects and folders) stored in a container
The following list-items example displays a list of items (objects and folders) stored in the specified container.

```
aws mediastore-data list-items \
    --endpoint-url {{https://aaabbbcccdddee.data.mediastore.us-west-2.amazonaws.com}}
```
Output:

```
{
    "Items": [
        {
            "Type": "OBJECT",
            "ContentLength": 3784,
            "Name": "setup.jpg",
            "ETag": "2aa333bbcc8d8d22d777e999c88d4aa9eeeeee4dd89ff7f55555a555555da6d3",
            "ContentType": "image/jpeg",
            "LastModified": 1563571859.379
        },
        {
            "Type": "FOLDER",
            "Name": "events"
        }
    ]
}
```
Example 2: To view a list of items (objects and folders) stored in a folder
The following list-items example displays a list of items (objects and folders) stored in the specified folder.

```
aws mediastore-data list-items \
    --endpoint-url {{https://aaabbbcccdddee.data.mediastore.us-west-2.amazonaws.com}} \
    --path {{events/baseball}}
```
Output:

```
{
    "Items": [
        {
            "ETag": "2aa333bbcc8d8d22d777e999c88d4aa9eeeeee4dd89ff7f55555a555555da6d3",
            "ContentType": "image/jpeg",
            "Type": "OBJECT",
            "ContentLength": 3860266,
            "LastModified": 1563573031.872,
            "Name": "setup.jpg"
        }
    ]
}
```
+  For API details, see [ListItems](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore-data/list-items.html) in *AWS CLI Command Reference*.

## put-object

<a name="mediastore-data_PutObject_cli_topic"></a>

The following code example shows how to use put-object.

AWS CLI
Example 1: To upload an object to a container
The following put-object example upload an object to the specified container.

```
aws mediastore-data put-object \
    --endpoint-url {{https://aaabbbcccdddee.data.mediastore.us-west-2.amazonaws.com}} \
    --body {{ReadMe.md}} \
    --path {{ReadMe.md}} \
    --cache-control {{"max-age=6, public"}} \
    --content-type {{binary/octet-stream}}
```
Output:

```
{
    "ContentSHA256": "f29bc64a9d3732b4b9035125fdb3285f5b6455778edca72414671e0ca3b2e0de",
    "StorageClass": "TEMPORAL",
    "ETag": "2aa333bbcc8d8d22d777e999c88d4aa9eeeeee4dd89ff7f55555a555555da6d3"
}
```
Example 2: To upload an object to a folder within a container
The following put-object example upload an object to the specified folder within a container.

```
aws mediastore-data put-object \
    --endpoint-url {{https://aaabbbcccdddee.data.mediastore.us-west-2.amazonaws.com}} \
    --body {{ReadMe.md}} \
    --path {{/september-events/ReadMe.md}} \
    --cache-control {{"max-age=6, public"}} \
    --content-type {{binary/octet-stream}}
```
Output:

```
{
    "ETag": "2aa333bbcc8d8d22d777e999c88d4aa9eeeeee4dd89ff7f55555a555555da6d3",
    "ContentSHA256": "f29bc64a9d3732b4b9035125fdb3285f5b6455778edca72414671e0ca3b2e0de",
    "StorageClass": "TEMPORAL"
}
```
+  For API details, see [PutObject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediastore-data/put-object.html) in *AWS CLI Command Reference*.
