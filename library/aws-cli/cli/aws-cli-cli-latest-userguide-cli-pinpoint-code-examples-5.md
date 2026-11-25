---
title: "Amazon Pinpoint examples using AWS CLI: get-campaigns (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Pinpoint examples using AWS CLI: get-campaigns (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples-6.md
---

# Amazon Pinpoint examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Pinpoint examples using AWS CLI: get-campaigns (cont. 2).

## get-campaigns (cont. 2)

For more information, see [Amazon Pinpoint campaigns](https://docs.aws.amazon.com/pinpoint/latest/userguide/campaigns.html) in the *Amazon Pinpoint User Guide*.
+  For API details, see [GetCampaigns](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/get-campaigns.html) in *AWS CLI Command Reference*.

## get-channels

<a name="pinpoint_GetChannels_cli_topic"></a>

The following code example shows how to use get-channels.

AWS CLI
To retrieves information about the history and status of each channel for an application
The following get-channels example retrieves information about the history and status of each channel for an application.

```
aws pinpoint get-channels \
    --application-id {{6e0b7591a90841d2b5d93fa11143e5a7}}
```
Output:

## get-channels (cont. 1)

```
{
    "ChannelsResponse": {
        "Channels": {
            "GCM": {
                "ApplicationId": "6e0b7591a90841d2b5d93fa11143e5a7",
                "CreationDate": "2019-10-08T18:28:23.182Z",
                "Enabled": true,
                "HasCredential": true,
                "Id": "gcm",
                "IsArchived": false,
                "LastModifiedDate": "2019-10-08T18:28:23.182Z",
                "Version": 1
            },
            "SMS": {
                "ApplicationId": "6e0b7591a90841d2b5d93fa11143e5a7",
                "CreationDate": "2019-10-08T18:39:18.511Z",
                "Enabled": true,
                "Id": "sms",
                "IsArchived": false,
                "LastModifiedDate": "2019-10-08T18:39:18.511Z",
                "Version": 1
            },
            "EMAIL": {
                "ApplicationId": "6e0b7591a90841d2b5d93fa11143e5a7",
                "CreationDate": "2019-10-08T18:27:23.990Z",
                "Enabled": true,
                "Id": "email",
                "IsArchived": false,
                "LastModifiedDate": "2019-10-08T18:27:23.990Z",
                "Version": 1
            },
            "IN_APP": {
                "Enabled": true,
                "IsArchived": false,
                "Version": 0
            }
        }
    }
}
```
For more information, see [Amazon Pinpoint channels](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels.html) in the *Amazon Pinpoint User Guide*.
+  For API details, see [GetChannels](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/get-channels.html) in *AWS CLI Command Reference*.

## get-email-channel

<a name="pinpoint_GetEmailChannel_cli_topic"></a>

The following code example shows how to use get-email-channel.

AWS CLI
To retrieve information about the status and settings of the Email channel for an application
The following get-email-channel example retrieves status and settings of the Email channel for an application.

```
aws pinpoint get-email-channel \
    --application-id {{6e0b7591a90841d2b5d93fa11143e5a7}}
```
Output:

```
{
    "EmailChannelResponse": {
        "ApplicationId": "6e0b7591a90841d2b5d93fa11143e5a7",
        "CreationDate": "2019-10-08T18:27:23.990Z",
        "Enabled": true,
        "FromAddress": "sender@example.com",
        "Id": "email",
        "Identity": "arn:aws:ses:us-west-2:AIDACKCEVSQ6C2EXAMPLE:identity/sender@example.com",
        "IsArchived": false,
        "LastModifiedDate": "2019-10-08T18:27:23.990Z",
        "MessagesPerSecond": 1,
        "Platform": "EMAIL",
        "RoleArn": "arn:aws:iam::AIDACKCEVSQ6C2EXAMPLE:role/pinpoint-events",
        "Version": 1
    }
}
```
For more information, see [Amazon Pinpoint email channel](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-email.html) in the *Amazon Pinpoint User Guide*.
+  For API details, see [GetEmailChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/get-email-channel.html) in *AWS CLI Command Reference*.
