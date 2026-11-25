---
title: "MediaConvert examples using AWS CLI: list-jobs (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaConvert examples using AWS CLI: list-jobs (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-18.md
---

# MediaConvert examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaConvert examples using AWS CLI: list-jobs (cont. 2).

## list-jobs (cont. 2)

For more information, see [Working with jobs](https://docs.aws.amazon.com/mediaconvert/latest/ug/working-with-jobs.html) in the *AWS Elemental MediaConvert User Guide*.
+  For API details, see [ListJobs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconvert/list-jobs.html) in *AWS CLI Command Reference*.

## list-presets

<a name="mediaconvert_ListPresets_cli_topic"></a>

The following code example shows how to use list-presets.

AWS CLI
Example 1: To list your custom output presets
The following list-presets example lists your custom output presets. To list the system presets, see the next example.

```
aws mediaconvert list-presets \
    --endpoint-url {{https://abcd1234.mediaconvert.us-west-2.amazonaws.com}}
```
Output:

## list-presets (cont. 1)

```
{
    "Presets": [
        {
            "Name": "SimpleMP4",
            "CreatedAt": 1568841521,
            "Settings": {
                "ContainerSettings": {
                    "Container": "MP4",
                    "Mp4Settings": {
                        "CslgAtom": "INCLUDE",
                        "FreeSpaceBox": "EXCLUDE",
                        "MoovPlacement": "PROGRESSIVE_DOWNLOAD"
                    }
                },
                "VideoDescription": {
                    "CodecSettings": {
                        "Codec": "H_264",
                        "H264Settings": {
                            "Bitrate": 400000,
                            "CodecProfile": "MAIN",
                            "RateControlMode": "CBR"
                        }
                    }
                },
                "AudioDescriptions": [
                    {
                        "CodecSettings": {
                            "Codec": "AAC",
                            "AacSettings": {
                                "Bitrate": 96000,
                                "CodingMode": "CODING_MODE_2_0",
                                "SampleRate": 48000
                            }
                        }
                    }
                ]
            },
            "Arn": "arn:aws:mediaconvert:us-west-2:123456789012:presets/SimpleMP4",
            "Type": "CUSTOM",
            "LastUpdated": 1568843141,
            "Description": "Creates basic MP4 file. No filtering or preproccessing."
        },
        {
            "Name": "SimpleTS",
            "CreatedAt": 1568843113,
            "Settings": {
                "ContainerSettings": {
                    "Container": "M2TS",
                    "M2tsSettings": {
                        "RateMode": "CBR"
                    }
                },
                "VideoDescription": {
                    "CodecSettings": {
                        "Codec": "H_264",
                        "H264Settings": {
                            "Bitrate": 400000,
                            "CodecProfile": "MAIN",
                            "RateControlMode": "CBR"
                        }
                    }
                },
                "AudioDescriptions": [
                    {
                        "CodecSettings": {
                            "Codec": "AAC",
                            "AacSettings": {
                                "Bitrate": 96000,
                                "CodingMode": "CODING_MODE_2_0",
                                "SampleRate": 48000
                            }
                        }
                    }
                ]
            },
            "Arn": "arn:aws:mediaconvert:us-west-2:123456789012:presets/SimpleTS",
            "Type": "CUSTOM",
            "LastUpdated": 1568843113,
            "Description": "Create a basic transport stream."
        }
    ]
}
```

## list-presets (cont. 2)

Example 2: To list the system output presets
The following list-presets example lists the available MediaConvert system presets. To list your custom presets, see the previous example.

```
aws mediaconvert list-presets \
    --list-by {{SYSTEM}} \
    --endpoint-url {{https://abcd1234.mediaconvert.us-west-2.amazonaws.com}}
```
Output:
