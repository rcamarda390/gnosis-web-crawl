---
title: "Amazon Pinpoint examples using AWS CLI: get-endpoint"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Pinpoint examples using AWS CLI: get-endpoint."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples-7.md
---

# Amazon Pinpoint examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Pinpoint examples using AWS CLI: get-endpoint.

## get-endpoint

<a name="pinpoint_GetEndpoint_cli_topic"></a>

The following code example shows how to use get-endpoint.

AWS CLI
To retrieve information about the settings and attributes of a specific endpoint for an application
The following get-endpoint example retrieves information about the settings and attributes of a specific endpoint for an application.

```
aws pinpoint get-endpoint \
    --application-id {{611e3e3cdd47474c9c1399a505665b91}} \
    --endpoint-id {{testendpoint}}
```
Output:

```
{
    "EndpointResponse": {
        "Address": "+11234567890",
        "ApplicationId": "611e3e3cdd47474c9c1399a505665b91",
        "Attributes": {},
        "ChannelType": "SMS",
        "CohortId": "63",
        "CreationDate": "2019-01-28T23:55:11.534Z",
        "EffectiveDate": "2021-08-06T00:04:51.763Z",
        "EndpointStatus": "ACTIVE",
        "Id": "testendpoint",
        "Location": {
            "Country": "USA"
        },
        "Metrics": {
            "SmsDelivered": 1.0
        },
        "OptOut": "ALL",
        "RequestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "User": {
            "UserAttributes": {
                "Age": [
                    "24"
                ]
            },
        "UserId": "testuser"
        }
    }
}
```
For more information, see [Add endpoints to Amazon Pinpoint](https://docs.aws.amazon.com/pinpoint/latest/developerguide/audience-define-endpoints.html) in the *Amazon Pinpoint Developer Guide*.
+  For API details, see [GetEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/get-endpoint.html) in *AWS CLI Command Reference*.

## get-gcm-channel

<a name="pinpoint_GetGcmChannel_cli_topic"></a>

The following code example shows how to use get-gcm-channel.

AWS CLI
To retrieve information about the status and settings of the GCM channel for an application
The following get-gcm-channel example retrieves information about the status and settings of the GCM channel for an application.

```
aws pinpoint get-gcm-channel \
    --application-id {{6e0b7591a90841d2b5d93fa11143e5a7}}
```
Output:

```
{
    "GCMChannelResponse": {
        "ApplicationId": "6e0b7591a90841d2b5d93fa11143e5a7",
        "CreationDate": "2019-10-08T18:28:23.182Z",
        "Enabled": true,
        "HasCredential": true,
        "Id": "gcm",
        "IsArchived": false,
        "LastModifiedDate": "2019-10-08T18:28:23.182Z",
        "Platform": "GCM",
        "Version": 1
    }
}
```
For more information, see [Amazon Pinpoint push notifications](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-push.html) in the *Amazon Pinpoint User Guide*.
+  For API details, see [GetGcmChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/get-gcm-channel.html) in *AWS CLI Command Reference*.

## get-sms-channel

<a name="pinpoint_GetSmsChannel_cli_topic"></a>

The following code example shows how to use get-sms-channel.

AWS CLI
To retrieve information about the status and settings of the SMS channel for an application
The following get-sms-channel example retrieves status and settings of the sms channel for an application.

```
aws pinpoint get-sms-channel \
    --application-id {{6e0b7591a90841d2b5d93fa11143e5a7}}
```
Output:

```
{
    "SMSChannelResponse": {
        "ApplicationId": "6e0b7591a90841d2b5d93fa11143e5a7",
        "CreationDate": "2019-10-08T18:39:18.511Z",
        "Enabled": true,
        "Id": "sms",
        "IsArchived": false,
        "LastModifiedDate": "2019-10-08T18:39:18.511Z",
        "Platform": "SMS",
        "PromotionalMessagesPerSecond": 20,
        "TransactionalMessagesPerSecond": 20,
        "Version": 1
    }
}
```
For more information, see [Managing the Amazon Pinpoint SMS channel](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-sms-manage.html) in the *Amazon Pinpoint User Guide*.
+  For API details, see [GetSmsChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/get-sms-channel.html) in *AWS CLI Command Reference*.
