---
title: "MediaLive examples using AWS CLI: create-channel (cont. 5)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_medialive_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaLive examples using AWS CLI: create-channel (cont. 5)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medialive-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medialive-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medialive-code-examples-5.md
---

# MediaLive examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_medialive_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaLive examples using AWS CLI: create-channel (cont. 5).

## create-channel (cont. 5)

```
{
    "Channel": {
        "Arn": "arn:aws:medialive:us-west-2:123456789012:channel/8765432",
        "ChannelClass": "STANDARD",
        "Destinations": [
            {
                "Id": "akamai-server-west",
                "Settings": [
                    {
                        "PasswordParam": "/medialive/examplecorp1",
                        "Url": "http://203.0.113.55/news/news_west",
                        "Username": "examplecorp"
                    },
                    {
                        "PasswordParam": "/medialive/examplecorp2",
                        "Url": "http://203.0.113.82/news/news_west",
                        "Username": "examplecorp"
                    }
                ]
            }
        ],
        "EgressEndpoints": [],
        "EncoderSettings": {
            "AudioDescriptions": [
                {
                    "AudioSelectorName": "English-Audio",
                    "CodecSettings": {
                        "AacSettings": {}
                    },
                    "Name": "Audio_EN"
                }
            ],
            "CaptionDescriptions": [
                {
                    "CaptionSelectorName": "English_embedded",
                    "DestinationSettings": {
                        "WebvttDestinationSettings": {}
                    },
                    "Name": "WebVTT_EN"
                }
            ],
            "OutputGroups": [
                {
                    "Name": "Akamai",
                    "OutputGroupSettings": {
                        "HlsGroupSettings": {
                            "Destination": {
                                "DestinationRefId": "akamai-server-west"
                            },
                            "HlsCdnSettings": {
                                "HlsBasicPutSettings": {}
                            }
                        }
                    },
                    "Outputs": [
                        {
                            "AudioDescriptionNames": [
                                "Audio_EN"
                            ],
                            "OutputName": "Video_and_audio",
                            "OutputSettings": {
                                "HlsOutputSettings": {
                                    "HlsSettings": {
                                        "StandardHlsSettings": {
                                            "M3u8Settings": {}
                                        }
                                    },
                                    "NameModifier": "_1"
                                }
                            },
                            "VideoDescriptionName": "Video_high"
                        },
                        {
                            "CaptionDescriptionNames": [
                                "WebVTT_EN"
                            ],
                            "OutputName": "Captions-WebVTT",
                            "OutputSettings": {
                                "HlsOutputSettings": {
                                    "HlsSettings": {
                                        "StandardHlsSettings": {
                                            "M3u8Settings": {}
                                        }
                                    },
                                    "NameModifier": "_2"
                                }
                            }
                        }
                    ]
                }
            ],
            "TimecodeConfig": {
                "Source": "EMBEDDED"
            },
            "VideoDescriptions": [
                {
                    "Height": 720,
                    "Name": "Video_high",
                    "Width": 1280
                }
            ]
        },
        "Id": "8765432",
        "InputAttachments": [
            {
                "InputAttachmentName": "local_news",
                "InputId": "1234567",
                "InputSettings": {
                    "AudioSelectors": [
                        {
                            "Name": "English-Audio",
                            "SelectorSettings": {
                                "AudioLanguageSelection": {
                                    "LanguageCode": "EN"
                                }
                            }
                        }
                    ],
                    "CaptionSelectors": [
                        {
                            "LanguageCode": "ENE",
                            "Name": "English_embedded"
                        }
                    ]
                }
            }
        ],
        "InputSpecification": {
            "Codec": "AVC",
            "MaximumBitrate": "MAX_20_MBPS",
            "Resolution": "HD"
        },
        "LogLevel": "DISABLED",
        "Name": "News_West",
        "PipelinesRunningCount": 0,
        "RoleArn": "arn:aws:iam::123456789012:role/MediaLiveAccessRole",
        "State": "CREATING",
        "Tags": {}
    }
}
```
