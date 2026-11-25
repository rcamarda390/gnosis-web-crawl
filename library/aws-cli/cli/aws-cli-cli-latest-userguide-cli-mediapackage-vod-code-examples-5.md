---
title: "MediaPackage VOD examples using AWS CLI: list-packaging-configurations (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage-vod_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaPackage VOD examples using AWS CLI: list-packaging-configurations (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-vod-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-vod-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediapackage-vod-code-examples-6.md
---

# MediaPackage VOD examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediapackage-vod_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaPackage VOD examples using AWS CLI: list-packaging-configurations (cont. 1).

## list-packaging-configurations (cont. 1)

```
{
    "PackagingConfigurations":[
        {
            "Arn":"arn:aws:mediapackage-vod:us-west-2:123456789012:packaging-configurations/CMAF",
            "Id":"CMAF",
            "PackagingGroupId":"Packaging_group_1",
            "CmafPackage":{
                "SegmentDurationSeconds":2,
                "HlsManifests":[
                    {
                        "AdMarkers":"NONE",
                        "RepeatExtXKey":false,
                        "ManifestName":"index",
                        "ProgramDateTimeIntervalSeconds":0,
                        "IncludeIframeOnlyStream":false
                    }
                ]
            }
        },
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
        },
        {
            "Arn":"arn:aws:mediapackage-vod:us-west-2:123456789012:packaging-configurations/HLS",
            "Id":"HLS",
            "PackagingGroupId":"Packaging_group_1",
            "HlsPackage":{
                "SegmentDurationSeconds":6,
                "UseAudioRenditionGroup":false,
                "HlsManifests":[
                    {
                        "AdMarkers":"NONE",
                        "RepeatExtXKey":false,
                        "ManifestName":"index",
                        "ProgramDateTimeIntervalSeconds":0,
                        "IncludeIframeOnlyStream":false
                    }
                ]
            }
        },
        {
            "Arn":"arn:aws:mediapackage-vod:us-west-2:123456789012:packaging-configurations/New_config_0_copy",
            "Id":"New_config_0_copy",
            "PackagingGroupId":"Packaging_group_1",
            "HlsPackage":{
                "SegmentDurationSeconds":6,
                "UseAudioRenditionGroup":false,
                "Encryption":{
                    "EncryptionMethod":"AWS_128",
                    "SpekeKeyProvider":{
                        "RoleArn":"arn:aws:iam:123456789012::role/SPEKERole",
                        "Url":"https://lfgubdvs97.execute-api.us-west-2.amazonaws.com/EkeStage/copyProtection/",
                        "SystemIds":[
                            "81376844-f976-481e-a84e-cc25d39b0b33"
                        ]
                    }
                },
                "HlsManifests":[
                    {
                        "AdMarkers":"NONE",
                        "RepeatExtXKey":false,
                        "ManifestName":"index",
                        "ProgramDateTimeIntervalSeconds":0,
                        "IncludeIframeOnlyStream":false
                    }
                ]
            }
        }
    ]
}
```

## list-packaging-configurations (cont. 2)

For more information, see [Viewing Packaging Configuration Details](https://docs.aws.amazon.com/mediapackage/latest/ug/pkg-cfig-view.html) in the *AWS Elemental MediaPackage User Guide*.
+  For API details, see [ListPackagingConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediapackage-vod/list-packaging-configurations.html) in *AWS CLI Command Reference*.
