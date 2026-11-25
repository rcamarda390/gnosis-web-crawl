---
title: "Amazon Pinpoint examples using AWS CLI: get-apns-channel"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Pinpoint examples using AWS CLI: get-apns-channel."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pinpoint-code-examples-3.md
---

# Amazon Pinpoint examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pinpoint_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Pinpoint examples using AWS CLI: get-apns-channel.

## get-apns-channel

<a name="pinpoint_GetApnsChannel_cli_topic"></a>

The following code example shows how to use get-apns-channel.

AWS CLI
To retrieve information about the status and settings of the APNs channel for an application
The following get-apns-channel example retrieves information about the status and settings of the APNs channel for an application.

```
aws pinpoint get-apns-channel \
    --application-id {{9ab1068eb0a6461c86cce7f27ce0efd7}}
```
Output:

```
{
    "APNSChannelResponse": {
        "ApplicationId": "9ab1068eb0a6461c86cce7f27ce0efd7",
        "CreationDate": "2019-05-09T21:54:45.082Z",
        "DefaultAuthenticationMethod": "CERTIFICATE",
        "Enabled": true,
        "HasCredential": true,
        "HasTokenKey": false,
        "Id": "apns",
        "IsArchived": false,
        "LastModifiedDate": "2019-05-09T22:04:01.067Z",
        "Platform": "APNS",
        "Version": 2
    }
}
```
For more information, see [Amazon Pinpoint push notifications](https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-push.html) in the *Amazon Pinpoint User Guide*.
+  For API details, see [GetApnsChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/get-apns-channel.html) in *AWS CLI Command Reference*.

## get-app

<a name="pinpoint_GetApp_cli_topic"></a>

The following code example shows how to use get-app.

AWS CLI
To retrieve information about an application (project)
The following get-app example retrieves information about an application (project).

```
aws pinpoint get-app \
    --application-id {{810c7aab86d42fb2b56c8c966example}}
```
Output:

```
{
    "ApplicationResponse": {
        "Arn": "arn:aws:mobiletargeting:us-west-2:AIDACKCEVSQ6C2EXAMPLE:apps/810c7aab86d42fb2b56c8c966example",
        "Id": "810c7aab86d42fb2b56c8c966example",
        "Name": "ExampleCorp",
        "tags": {
                "Year": "2019",
                "Stack": "Production"
            }
    }
}
```
For more information, see [Managing Amazon Pinpoint projects](https://docs.aws.amazon.com/pinpoint/latest/userguide/projects-manage.html) in the *Amazon Pinpoint User Guide*.
+  For API details, see [GetApp](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pinpoint/get-app.html) in *AWS CLI Command Reference*.

## get-apps

<a name="pinpoint_GetApps_cli_topic"></a>

The following code example shows how to use get-apps.

AWS CLI
To retrieve information about all of your applications
The following get-apps example retrieves information about all of your applications (projects).

```
aws pinpoint get-apps
```
Output:
