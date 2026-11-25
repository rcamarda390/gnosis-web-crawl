---
title: "MediaPackage VOD examples using AWS CLI: create-packaging-configuration (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage-vod_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaPackage VOD examples using AWS CLI: create-packaging-configuration (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-vod-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-vod-code-examples-3.md
---

# MediaPackage VOD examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage-vod_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaPackage VOD examples using AWS CLI: create-packaging-configuration (cont. 1).

## create-packaging-configuration (cont. 1)

```
{
    "Arn":"arn:aws:mediapackage-vod:us-west-2:123456789012:packaging-configurations/new_hls",
    "Id":"new_hls",
    "PackagingGroupId":"hls_chicken",
    "HlsPackage":{
        "SegmentDurationSeconds":6,
        "UseAudioRenditionGroup":false,
        "HlsManifests":[
            {
                "AdMarkers":"NONE",
                "IncludeIframeOnlyStream":false,
                "ManifestName":"string",
                "ProgramDateTimeIntervalSeconds":60,
                "RepeatExtXKey":true,
                "StreamSelection":{
                    "MaxVideoBitsPerSecond":1000,
                    "MinVideoBitsPerSecond":0,
                    "StreamOrder":"ORIGINAL"
                }
            }
        ]
    }
}
```
For more information, see [Creating a Packaging Configuration](https://docs.aws.amazon.com/mediapackage/latest/ug/pkg-cfig-create.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [CreatePackagingConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage-vod/create-packaging-configuration.html) in *AWS CLI Command Reference*.

## create-packaging-group

<a name="mediapackage-vod_CreatePackagingGroup_cli_topic"></a>

The following code example shows how to use create-packaging-group.

AWS CLI
To create a packaging group
The following create-packaging-group example lists all of the packaging groups that are configured in the current AWS account.

```
aws mediapackage-vod create-packaging-group \
    --id {{hls_chicken}}
```
Output:

```
{
    "Arn": "arn:aws:mediapackage-vod:us-west-2:123456789012:packaging-groups/hls_chicken",
    "Id": "hls_chicken"
}
```
For more information, see [Creating a Packaging Group](https://docs.aws.amazon.com/mediapackage/latest/ug/pkg-group-create.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [CreatePackagingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage-vod/create-packaging-group.html) in *AWS CLI Command Reference*.

## delete-asset

<a name="mediapackage-vod_DeleteAsset_cli_topic"></a>

The following code example shows how to use delete-asset.

AWS CLI
To delete an asset
The following delete-asset example deletes the asset named 30sec_chicken.

```
aws mediapackage-vod delete-asset \
    --id {{30sec_chicken}}
```
This command produces no output.
For more information, see [Deleting an Asset](https://docs.aws.amazon.com/mediapackage/latest/ug/asset-delete.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [DeleteAsset](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage-vod/delete-asset.html) in *AWS CLI Command Reference*.

## delete-packaging-configuration

<a name="mediapackage-vod_DeletePackagingConfiguration_cli_topic"></a>

The following code example shows how to use delete-packaging-configuration.

AWS CLI
To delete a packaging configuration
The following delete-packaging-configuration example deletes the packaging configuration named CMAF.

```
aws mediapackage-vod delete-packaging-configuration \
    --id {{CMAF}}
```
This command produces no output.
For more information, see [Deleting a Packaging Configuration](https://docs.aws.amazon.com/mediapackage/latest/ug/pkg-cfig-delete.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [DeletePackagingConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage-vod/delete-packaging-configuration.html) in *AWS CLI Command Reference*.
