---
title: "MediaPackage examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaPackage examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-code-examples-2.md
---

# MediaPackage examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaPackage examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with MediaPackage.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-channel

<a name="mediapackage_CreateChannel_cli_topic"></a>

The following code example shows how to use create-channel.

AWS CLI
To create a channel
The following create-channel example creates a channel named sportschannel in the current account.

```
aws mediapackage create-channel \
    --id {{sportschannel}}
```
Output:

```
{
    "Arn": "arn:aws:mediapackage:us-west-2:111222333:channels/6d345804ec3f46c9b454a91d4a80d0e0",
    "HlsIngest": {
        "IngestEndpoints": [
            {
                "Id": "6d345804ec3f46c9b454a91d4a80d0e0",
                "Password": "generatedwebdavpassword1",
                "Url": "https://f31c86aed53b815a.mediapackage.us-west-2.amazonaws.com/in/v2/6d345804ec3f46c9b454a91d4a80d0e0/6d345804ec3f46c9b454a91d4a80d0e0/channel",
                "Username": "generatedwebdavusername1"
            },
            {
                "Id": "2daa32878af24803b24183727211b8ff",
                "Password": "generatedwebdavpassword2",
                "Url": "https://6ebbe7e04c4b0afa.mediapackage.us-west-2.amazonaws.com/in/v2/6d345804ec3f46c9b454a91d4a80d0e0/2daa32878af24803b24183727211b8ff/channel",
                "Username": "generatedwebdavusername2"
            }
        ]
    },
    "Id": "sportschannel",
    "Tags": {
        "region": "west"
    }
}
```
For more information, see [Creating a Channel](https://docs.aws.amazon.com/mediapackage/latest/ug/channels-create.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [CreateChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage/create-channel.html) in *AWS CLI Command Reference*.

## create-origin-endpoint

<a name="mediapackage_CreateOriginEndpoint_cli_topic"></a>

The following code example shows how to use create-origin-endpoint.

AWS CLI
To create an origin endpoint
The following create-origin-endpoint example creates an origin endpoint named cmafsports with the package settings provided in a JSON file and specified endpoint settings.

```
aws mediapackage create-origin-endpoint \
    --channel-id {{sportschannel}} \
    --id {{cmafsports}} \
    --cmaf-package {{file://file/path/cmafpkg.json}} \
    --description {{"cmaf output of sports"}} \
    --id {{cmaf_sports}} \
    --manifest-name {{sports_channel}} \
    --startover-window-seconds {{300}} \
    --tags {{region=west,media=sports}} \
    --time-delay-seconds {{10}}
```
Contents of cmafpkg.json:

```
{
    "HlsManifests": [
        {
            "AdMarkers": "PASSTHROUGH",
            "Id": "cmaf_sports_endpoint",
            "IncludeIframeOnlyStream": true,
            "ManifestName": "index",
            "PlaylistType": "EVENT",
            "PlaylistWindowSeconds": 300,
            "ProgramDateTimeIntervalSeconds": 300
        }
    ],
    "SegmentDurationSeconds": 2,
    "SegmentPrefix": "sportschannel"
}
```
Output:
