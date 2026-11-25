---
title: "Amazon Pinpoint examples using AWS CLI: get-sms-template"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Pinpoint examples using AWS CLI: get-sms-template."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples-8.md
---

# Amazon Pinpoint examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Pinpoint examples using AWS CLI: get-sms-template.

## get-sms-template

<a name="pinpoint_GetSmsTemplate_cli_topic"></a>

The following code example shows how to use get-sms-template.

AWS CLI
To retrieve the content and settings of a message template for messages that are sent through the SMS channel
The following get-sms-template example retrieves the content and settings of a SMS message template.

```
aws pinpoint get-sms-template \
    --template-name {{TestTemplate}}
```
Output:

```
{
    "SMSTemplateResponse": {
        "Arn": "arn:aws:mobiletargeting:us-west-2:AIDACKCEVSQ6C2EXAMPLE:templates/TestTemplate/SMS",
        "Body": "hello\n how are you?\n food is good",
        "CreationDate": "2023-06-20T21:37:30.124Z",
        "LastModifiedDate": "2023-06-20T21:37:30.124Z",
        "tags": {},
        "TemplateDescription": "Test SMS Template",
        "TemplateName": "TestTemplate",
        "TemplateType": "SMS",
        "Version": "1"
    }
}
```
For more information, see [Amazon Pinpoint message templates](https://docs.aws.amazon.com/pinpoint/latest/userguide/messages-templates.html) in the *Amazon Pinpoint User Guide*.
+  For API details, see [GetSmsTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/get-sms-template.html) in *AWS CLI Command Reference*.

## get-voice-channel

<a name="pinpoint_GetVoiceChannel_cli_topic"></a>

The following code example shows how to use get-voice-channel.

AWS CLI
To retrieve information about the status and settings of the voice channel for an application
The following get-voice-channel example retrieves status and settings of the voice channel for an application.

```
aws pinpoint get-voice-channel \
    --application-id {{6e0b7591a90841d2b5d93fa11143e5a7}}
```
Output:

```
{
    "VoiceChannelResponse": {
        "ApplicationId": "6e0b7591a90841d2b5d93fa11143e5a7",
        "CreationDate": "2022-04-28T00:17:03.836Z",
        "Enabled": true,
        "Id": "voice",
        "IsArchived": false,
        "LastModifiedDate": "2022-04-28T00:17:03.836Z",
        "Platform": "VOICE",
        "Version": 1
    }
}
```
For more information, see [Managing the Amazon Pinpoint voice channel](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-voice-manage.html) in the *Amazon Pinpoint User Guide*.
+  For API details, see [GetVoiceChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/get-voice-channel.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="pinpoint_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To retrieve a list of tags for a resource
The following list-tags-for-resource example retrieves all the tags (key names and values) that are associated with the specified resource.

```
aws pinpoint list-tags-for-resource \
    --resource-arn {{arn:aws:mobiletargeting:us-west-2:AIDACKCEVSQ6C2EXAMPLE:apps/810c7aab86d42fb2b56c8c966example}}
```
Output:

```
{
    "TagsModel": {
        "tags": {
            "Year": "2019",
            "Stack": "Production"
        }
    }
}
```
For more information, see [Manage Amazon Pinpoint resource tags](https://docs.aws.amazon.com/pinpoint/latest/developerguide/tagging-resources.html) in the *Amazon Pinpoint Developer Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/list-tags-for-resource.html) in *AWS CLI Command Reference*.
