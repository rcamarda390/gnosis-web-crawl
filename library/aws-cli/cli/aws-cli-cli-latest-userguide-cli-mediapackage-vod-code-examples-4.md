---
title: "MediaPackage VOD examples using AWS CLI: describe-packaging-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage-vod_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaPackage VOD examples using AWS CLI: describe-packaging-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-vod-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-vod-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-vod-code-examples-5.md
---

# MediaPackage VOD examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage-vod_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaPackage VOD examples using AWS CLI: describe-packaging-group.

## describe-packaging-group

<a name="mediapackage-vod_DescribePackagingGroup_cli_topic"></a>

The following code example shows how to use describe-packaging-group.

AWS CLI
To describe a packaging group
The following describe-packaging-group example displays all of the details of the packaging group named Packaging_group_1.

```
aws mediapackage-vod describe-packaging-group \
    --id {{Packaging_group_1}}
```
Output:

```
{
    "Arn": "arn:aws:mediapackage-vod:us-west-2:123456789012:packaging-groups/Packaging_group_1",
    "Id": "Packaging_group_1"
}
```
For more information, see [Viewing Packaging Group Details](https://docs.aws.amazon.com/mediapackage/latest/ug/pkg-group-view.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [DescribePackagingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage-vod/describe-packaging-group.html) in *AWS CLI Command Reference*.

## list-assets

<a name="mediapackage-vod_ListAssets_cli_topic"></a>

The following code example shows how to use list-assets.

AWS CLI
To list all assets
The following list-assets example lists all of the assets that are configured in the current AWS account.

```
aws mediapackage-vod list-assets
```
Output:

```
{
    "Assets": [
        {
            "Arn": "arn:aws:mediapackage-vod:us-west-2:123456789012:assets/30sec_chicken",
            "Id": "30sec_chicken",
            "PackagingGroupId": "Packaging_group_1",
            "SourceArn": "arn:aws:s3::123456789012:video-bucket/A/30sec_chicken.smil",
            "SourceRoleArn": "arn:aws:iam::123456789012:role/EMP_Vod"
        }
    ]
}
```
For more information, see [Viewing Asset Details](https://docs.aws.amazon.com/mediapackage/latest/ug/asset-view.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [ListAssets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage-vod/list-assets.html) in *AWS CLI Command Reference*.

## list-packaging-configurations

<a name="mediapackage-vod_ListPackagingConfigurations_cli_topic"></a>

The following code example shows how to use list-packaging-configurations.

AWS CLI
To list all packaging configurations
The following list-packaging-configurations example lists all of the packaging configurations that are configured on the packaging group named Packaging_group_1.

```
aws mediapackage-vod list-packaging-configurations \
    --packaging-group-id {{Packaging_group_1}}
```
Output:
