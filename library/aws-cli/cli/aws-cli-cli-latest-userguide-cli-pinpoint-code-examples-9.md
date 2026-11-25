---
title: "Amazon Pinpoint examples using AWS CLI: send-users-messages"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Pinpoint examples using AWS CLI: send-users-messages."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples-10.md
---

# Amazon Pinpoint examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Pinpoint examples using AWS CLI: send-users-messages.

## send-users-messages

<a name="pinpoint_SendUsersMessages_cli_topic"></a>

The following code example shows how to use send-users-messages.

AWS CLI
To send SMS message for an user of an application
The following send-users-messages example sends a direct message for an user of an application.

```
aws pinpoint send-users-messages \
    --application-id {{611e3e3cdd47474c9c1399a505665b91}} \
    --send-users-message-request {{file://myfile.json}}
```
Contents of myfile.json:

```
{
    "MessageConfiguration": {
        "SMSMessage": {
            "Body": "hello, how are you?"
        }
    },
    "Users": {
        "testuser": {}
    }
}
```
Output:

```
{
    "SendUsersMessageResponse": {
        "ApplicationId": "611e3e3cdd47474c9c1399a505665b91",
        "RequestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "Result": {
            "testuser": {
                "testuserendpoint": {
                    "DeliveryStatus": "SUCCESSFUL",
                    "MessageId": "7qu4hk5bqhda3i7i2n4pjf98qcuh8b7p45ifsmo0",
                    "StatusCode": 200,
                    "StatusMessage": "MessageId: 7qu4hk5bqhda3i7i2n4pjf98qcuh8b7p45ifsmo0",
                    "Address": "+12345678900"
                }
            }
        }
    }
}
```
For more information, see [Amazon Pinpoint SMS channel](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-sms.html) in the *Amazon Pinpoint User Guide*.
+  For API details, see [SendUsersMessages](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/send-users-messages.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="pinpoint_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add tags to a resource
The following tag-resource example adds two tags (key names and values) to a resource.

```
aws pinpoint tag-resource \
    --resource-arn {{arn:aws:mobiletargeting:us-west-2:AIDACKCEVSQ6C2EXAMPLE:apps/810c7aab86d42fb2b56c8c966example}} \
    --tags-model {{tags={Stack=Production,Year=2019}}}
```
This command produces no output.
For more information, see [Manage Amazon Pinpoint resource tags](https://docs.aws.amazon.com/pinpoint/latest/developerguide/tagging-resources.html) in the *Amazon Pinpoint Developer Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="pinpoint_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
Example 1: To remove a tag from a resource
The following untag-resource example removes the specified tag (key name and value) from a resource.

```
aws pinpoint untag-resource \
    --resource-arn {{arn:aws:mobiletargeting:us-west-2:AIDACKCEVSQ6C2EXAMPLE:apps/810c7aab86d42fb2b56c8c966example}} \
    --tag-keys {{Year}}
```
This command produces no output.
For more information, see [Manage Amazon Pinpoint resource tags](https://docs.aws.amazon.com/pinpoint/latest/developerguide/tagging-resources.html) in the *Amazon Pinpoint Developer Guide*.
Example 2: To remove multiple tags from a resource
The following untag-resource example removes the specified tags (key names and values) from a resource.

```
aws pinpoint untag-resource \
    --resource-arn {{arn:aws:mobiletargeting:us-west-2:AIDACKCEVSQ6C2EXAMPLE:apps/810c7aab86d42fb2b56c8c966example}} \
    --tag-keys {{Year}} {{Stack}}
```
This command produces no output.
For more information, see [Manage Amazon Pinpoint resource tags](https://docs.aws.amazon.com/pinpoint/latest/developerguide/tagging-resources.html) in the *Amazon Pinpoint Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/untag-resource.html) in *AWS CLI Command Reference*.
