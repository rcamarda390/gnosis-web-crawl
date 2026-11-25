---
title: "MediaPackage examples using AWS CLI: rotate-ingest-endpoint-credentials"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaPackage examples using AWS CLI: rotate-ingest-endpoint-credentials."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-code-examples-7.md
---

# MediaPackage examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaPackage examples using AWS CLI: rotate-ingest-endpoint-credentials.

## rotate-ingest-endpoint-credentials

<a name="mediapackage_RotateIngestEndpointCredentials_cli_topic"></a>

The following code example shows how to use rotate-ingest-endpoint-credentials.

AWS CLI
To rotate ingest credentials
The following rotate-ingest-endpoint-credentials example rotates the WebDAV username and password for the specified ingest endpoint.

```
aws mediapackage rotate-ingest-endpoint-credentials \
    --id {{test}} \
    --ingest-endpoint-id {{584797f1740548c389a273585dd22a63}}
```
Output:

```
{
    "Arn": "arn:aws:mediapackage:us-west-2:111222333:channels/584797f1740548c389a273585dd22a63",
    "HlsIngest": {
        "IngestEndpoints": [
            {
                "Id": "584797f1740548c389a273585dd22a63",
                "Password": "webdavregeneratedpassword1",
                "Url": "https://9be9c4405c474882.mediapackage.us-west-2.amazonaws.com/in/v2/584797f1740548c389a273585dd22a63/584797f1740548c389a273585dd22a63/channel",
                "Username": "webdavregeneratedusername1"
            },
            {
                "Id": "7d187c8616fd455f88aaa5a9fcf74442",
                "Password": "webdavgeneratedpassword2",
                "Url": "https://7bf454c57220328d.mediapackage.us-west-2.amazonaws.com/in/v2/584797f1740548c389a273585dd22a63/7d187c8616fd455f88aaa5a9fcf74442/channel",
                "Username": "webdavgeneratedusername2"
            }
        ]
    },
    "Id": "test",
    "Tags": {}
}
```
For more information, see [Rotating Credentials on an Input URL](https://docs.aws.amazon.com/mediapackage/latest/ug/channels-rotate-creds) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [RotateIngestEndpointCredentials](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage/rotate-ingest-endpoint-credentials.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="mediapackage_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add a tag to a resource
The following tag-resource example adds a region=west key and value pair to the specified resource.

```
aws mediapackage tag-resource \
    --resource-arn {{arn:aws:mediapackage:us-west-2:111222333:channels/6d345804ec3f46c9b454a91d4a80d0e0}} \
    --tags {{region=west}}
```
This command produces no output.
For more information, see [Tagging Resources in AWS Elemental MediaPackage](https://docs.aws.amazon.com/mediapackage/latest/ug/tagging.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="mediapackage_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a resource
The following untag-resource example removes the tag with the key region from the specified channel.

```
aws mediapackage untag-resource \
    --resource-arn {{arn:aws:mediapackage:us-west-2:111222333:channels/6d345804ec3f46c9b454a91d4a80d0e0}} \
    --tag-keys {{region}}
```
This command produces no output.
For more information, see [Tagging Resources in AWS Elemental MediaPackage](https://docs.aws.amazon.com/mediapackage/latest/ug/tagging.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage/untag-resource.html) in *AWS CLI Command Reference*.
