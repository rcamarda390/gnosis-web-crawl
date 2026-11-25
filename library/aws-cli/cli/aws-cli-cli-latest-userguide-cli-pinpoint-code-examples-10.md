---
title: "Amazon Pinpoint examples using AWS CLI: update-sms-channel"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Pinpoint examples using AWS CLI: update-sms-channel."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples-9.md
---

# Amazon Pinpoint examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Pinpoint examples using AWS CLI: update-sms-channel.

## update-sms-channel

<a name="pinpoint_UpdateSmsChannel_cli_topic"></a>

The following code example shows how to use update-sms-channel.

AWS CLI
To enable SMS channel or to update the status and settings of the SMS channel for an application.
The following update-sms-channel example enables SMS channel for an SMS channel for an application.

```
aws pinpoint update-sms-channel \
    --application-id {{611e3e3cdd47474c9c1399a505665b91}} \
    --sms-channel-request {{Enabled=true}}
```
Output:

```
{
    "SMSChannelResponse": {
        "ApplicationId": "611e3e3cdd47474c9c1399a505665b91",
        "CreationDate": "2019-01-28T23:25:25.224Z",
        "Enabled": true,
        "Id": "sms",
        "IsArchived": false,
        "LastModifiedDate": "2023-05-18T23:22:50.977Z",
        "Platform": "SMS",
        "PromotionalMessagesPerSecond": 20,
        "TransactionalMessagesPerSecond": 20,
        "Version": 3
    }
}
```
For more information, see [Amazon Pinpoint SMS channel](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-sms.html) in the *Amazon Pinpoint User Guide*.
+  For API details, see [UpdateSmsChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/update-sms-channel.html) in *AWS CLI Command Reference*.
