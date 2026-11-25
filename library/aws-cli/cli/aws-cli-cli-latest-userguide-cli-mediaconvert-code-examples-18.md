---
title: "MediaConvert examples using AWS CLI: list-presets (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaConvert examples using AWS CLI: list-presets (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-mediaconvert-code-examples-19.md
---

# MediaConvert examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_mediaconvert_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaConvert examples using AWS CLI: list-presets (cont. 3).

## list-presets (cont. 3)

```
{
    "Presets": [
        {
            "Arn": "arn:aws:mediaconvert:us-west-2:123456789012:presets/System-Avc_16x9_1080p_29_97fps_8500kbps",
            "Name": "System-Avc_16x9_1080p_29_97fps_8500kbps",
            "CreatedAt": 1568321789,
            "Description": "Wifi, 1920x1080, 16:9, 29.97fps, 8500kbps",
            "LastUpdated": 1568321789,
            "Type": "SYSTEM",
            "Category": "HLS",
            "Settings": {
                "ContainerSettings": {
                    "Container": "M3U8"
                },
                "VideoDescription": {
                    "Width": 1920,
                    "Height": 1080,
                    "CodecSettings": {
                        "Codec": "H_264",
                        "H264Settings": {
                            "Bitrate": 8500000,
                            "CodecProfile": "MAIN",
                            "RateControlMode": "CBR",
                            "FramerateControl": "SPECIFIED",
                            "FramerateNumerator": 30000,
                            "FramerateDenominator": 1001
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
            }
        },
        {
            "Arn": "arn:aws:mediaconvert:us-west-2:123456789012:presets/System-Xdcam_HD_1080i_29_97fps_35mpbs",
            "Name": "System-Xdcam_HD_1080i_29_97fps_35mpbs",
            "CreatedAt": 1568321790,
            "Description": "XDCAM MPEG HD, 1920x1080i, 29.97fps, 35mbps",
            "LastUpdated": 1568321790,
            "Type": "SYSTEM",
            "Category": "MXF",
            "Settings": {
                "ContainerSettings": {
                    "Container": "MXF"
                },
                "VideoDescription": {
                    "Width": 1920,
                    "Height": 1080,
                    "CodecSettings": {
                        "Codec": "MPEG2",
                        "Mpeg2Settings": {
                            "Bitrate": 35000000,
                            "CodecLevel": "HIGH",
                            "CodecProfile": "MAIN",
                            "InterlaceMode": "TOP_FIELD",
                            "RateControlMode": "VBR",
                            "MaxBitrate": 35000000,
                            "FramerateControl": "SPECIFIED",
                            "FramerateNumerator": 30000,
                            "FramerateDenominator": 1001
                        }
                    }
                },
                "AudioDescriptions": [
                    {
                        "CodecSettings": {
                            "Codec": "WAV",
                            "WavSettings": {
                                "BitDepth": 24,
                                "Channels": 2,
                                "SampleRate": 48000
                            }
                        }
                    }
                ]
            }
        }
    ]
}
```

## list-presets (cont. 4)

For more information, see [Working with AWS Elemental MediaConvert Output Presets](https://docs.aws.amazon.com/mediaconvert/latest/ug/working-with-presets.html) in the *AWS Elemental MediaConvert User Guide*.
+  For API details, see [ListPresets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/mediaconvert/list-presets.html) in *AWS CLI Command Reference*.
