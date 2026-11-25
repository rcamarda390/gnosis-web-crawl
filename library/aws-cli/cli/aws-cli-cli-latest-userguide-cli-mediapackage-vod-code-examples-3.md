---
title: "MediaPackage VOD examples using AWS CLI: delete-packaging-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage-vod_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaPackage VOD examples using AWS CLI: delete-packaging-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-vod-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-vod-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-vod-code-examples-4.md
---

# MediaPackage VOD examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage-vod_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaPackage VOD examples using AWS CLI: delete-packaging-group.

## delete-packaging-group

<a name="mediapackage-vod_DeletePackagingGroup_cli_topic"></a>

The following code example shows how to use delete-packaging-group.

AWS CLI
To delete a packaging group
The following delete-packaging-group example deletes the packaging group named Dash_widevine.

```
aws mediapackage-vod delete-packaging-group \
    --id {{Dash_widevine}}
```
This command produces no output.
For more information, see [Deleting a Packaging Group](https://docs.aws.amazon.com/mediapackage/latest/ug/pkg-group-delete.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [DeletePackagingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage-vod/delete-packaging-group.html) in *AWS CLI Command Reference*.

## describe-asset

<a name="mediapackage-vod_DescribeAsset_cli_topic"></a>

The following code example shows how to use describe-asset.

AWS CLI
To describe an asset
The following describe-asset example displays all of the details of the asset named 30sec_chicken.

```
aws mediapackage-vod describe-asset \
    --id {{30sec_chicken}}
```
Output:

```
{
    "Arn":"arn:aws:mediapackage-vod:us-west-2:123456789012:assets/30sec_chicken",
    "Id":"30sec_chicken",
    "PackagingGroupId":"Packaging_group_1",
    "SourceArn":"arn:aws:s3::123456789012:video-bucket/A/30sec_chicken.smil",
    "SourceRoleArn":"arn:aws:iam::123456789012:role/EMP_Vod",
    "EgressEndpoints":[
        {
            "PackagingConfigurationId":"DASH",
            "Url":"https://a5f46a44118ba3e3724ef39ef532e701.egress.mediapackage-vod.us-west-2.amazonaws.com/out/v1/aad7962c569946119c2d5a691be5663c/66c25aff456d463aae0855172b3beb27/4ddfda6da17c4c279a1b8401cba31892/index.mpd"
        },
        {
            "PackagingConfigurationId":"HLS",
            "Url":"https://a5f46a44118ba3e3724ef39ef532e701.egress.mediapackage-vod.us-west-2.amazonaws.com/out/v1/aad7962c569946119c2d5a691be5663c/6e5bf286a3414254a2bf0d22ae148d7e/06b5875b4d004c3cbdc4da2dc4d14638/index.m3u8"
        },
        {
            "PackagingConfigurationId":"CMAF",
            "Url":"https://a5f46a44118ba3e3724ef39ef532e701.egress.mediapackage-vod.us-west-2.amazonaws.com/out/v1/aad7962c569946119c2d5a691be5663c/628fb5d8d89e4702958b020af27fde0e/05eb0622a4064238ad6330a443aff7f7/index.m3u8"
        }
    ]
}
```
For more information, see [Viewing Asset Details](https://docs.aws.amazon.com/mediapackage/latest/ug/asset-view.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [DescribeAsset](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage-vod/describe-asset.html) in *AWS CLI Command Reference*.

## describe-packaging-configuration

<a name="mediapackage-vod_DescribePackagingConfiguration_cli_topic"></a>

The following code example shows how to use describe-packaging-configuration.

AWS CLI
To describe a packaging configuration
The following describe-packaging-configuration example displays all of the details of the packaging configuration named DASH.

```
aws mediapackage-vod describe-packaging-configuration \
    --id {{DASH}}
```
Output:

```
{
    "Arn":"arn:aws:mediapackage-vod:us-west-2:123456789012:packaging-configurations/DASH",
    "Id":"DASH",
    "PackagingGroupId":"Packaging_group_1",
    "DashPackage":{
        "SegmentDurationSeconds":2,
        "DashManifests":[
            {
                "ManifestName":"index",
                "MinBufferTimeSeconds":30,
                "Profile":"NONE"
            }
        ]
    }
}
```
For more information, see [Viewing Packaging Configuration Details](https://docs.aws.amazon.com/mediapackage/latest/ug/pkg-cfig-view.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [DescribePackagingConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage-vod/describe-packaging-configuration.html) in *AWS CLI Command Reference*.
