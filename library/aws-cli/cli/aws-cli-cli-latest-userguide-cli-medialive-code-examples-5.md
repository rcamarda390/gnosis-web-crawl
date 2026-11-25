---
title: "MediaLive examples using AWS CLI: create-channel (cont. 6)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_medialive_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MediaLive examples using AWS CLI: create-channel (cont. 6)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medialive-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medialive-code-examples-4.md
---

# MediaLive examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_medialive_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MediaLive examples using AWS CLI: create-channel (cont. 6).

## create-channel (cont. 6)

For more information, see [Creating a Channel from Scratch](https://docs.aws.amazon.com/medialive/latest/ug/creating-channel-scratch.html) in the *AWS Elemental MediaLive User Guide*.
+  For API details, see [CreateChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/medialive/create-channel.html) in *AWS CLI Command Reference*.

## create-input

<a name="medialive_CreateInput_cli_topic"></a>

The following code example shows how to use create-input.

AWS CLI
To create an input
The following create-input example creates an HLS PULL input by passing in a JSON file that contains the parameters that apply to this type of input. The JSON for this example input specifies two sources (addresses) to the input, in order to support redundancy in the ingest. These addresses require passwords.

```
aws medialive create-input \
    --cli-input-json {{file://input-hls-pull-news.json}}
```
Contents of input-hls-pull-news.json:

```
{
    "Name": "local_news",
    "RequestId": "cli000059",
    "Sources": [
        {
            "Url": "https://203.0.113.13/newschannel/anytownusa.m3u8",
            "Username": "examplecorp",
            "PasswordParam": "/medialive/examplecorp1"
        },
        {
            "Url": "https://198.51.100.54/fillervideos/oceanwaves.mp4",
            "Username": "examplecorp",
            "PasswordParam": "examplecorp2"
        }
    ],
    "Type": "URL_PULL"
}
```
The output repeats back the contents of the JSON file, plus the following values. All parameters are ordered alphabetically.
Arn for the input. The last part of the ARN is the unique input ID.Attached Channels, which is always empty for a newly created input.Destinations, which is empty in this example because it is used only with a PUSH input.Id for the input, the same as the ID in the ARN.MediaConnectFlows, which is empty in this example because it is used only with an input of type MediaConnect.SecurityGroups, which is empty in this example because it is used only with a PUSH input.State of this input.Tags, which is empty (the default for this parameter).
Output:

## create-input (cont. 1)

```
{
    "Input": {
        "Arn": "arn:aws:medialive:us-west-2:123456789012:input/1234567",
        "AttachedChannels": [],
        "Destinations": [],
        "Id": "1234567",
        "InputClass": "STANDARD",
        "InputSourceType": "STATIC",
        "MediaConnectFlows": [],
        "Name": "local_news",
        "SecurityGroups": [],
        "Sources": [
            {
                "PasswordParam": "/medialive/examplecorp1",
                "Url": "https://203.0.113.13/newschannel/anytownusa.m3u8",
                "Username": "examplecorp"
            },
            {
                "PasswordParam": "examplecorp2",
                "Url": "https://198.51.100.54/fillervideos/oceanwaves.mp4",
                "Username": "examplecorp"
            }
        ],
        "State": "DETACHED",
        "Tags": {},
        "Type": "URL_PULL"
    }
}
```
For more information, see [Creating an Input](https://docs.aws.amazon.com/medialive/latest/ug/create-input.html) in the *AWS Elemental MediaLive User Guide*.
+  For API details, see [CreateInput](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/medialive/create-input.html) in *AWS CLI Command Reference*.
