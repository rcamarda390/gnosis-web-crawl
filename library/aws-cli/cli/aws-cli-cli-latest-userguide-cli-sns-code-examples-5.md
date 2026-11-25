---
title: "Amazon SNS examples using AWS CLI: list-endpoints-by-platform-application"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SNS examples using AWS CLI: list-endpoints-by-platform-application."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-sns-code-examples-6.md
---

# Amazon SNS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_sns_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SNS examples using AWS CLI: list-endpoints-by-platform-application.

## list-endpoints-by-platform-application

<a name="sns_ListEndpointsByPlatformApplication_cli_topic"></a>

The following code example shows how to use list-endpoints-by-platform-application.

AWS CLI
To list the endpoints for a platform application
The following list-endpoints-by-platform-application example lists the endpoints and endpoint attributes for the specified platform application.

```
aws sns list-endpoints-by-platform-application \
    --platform-application-arn {{arn:aws:sns:us-west-2:123456789012:app/GCM/MyApplication}}
```
Output:

```
{
    "Endpoints": [
        {
            "Attributes": {
                "Token": "EXAMPLE12345",
                "Enabled": "true"
            },
            "EndpointArn": "arn:aws:sns:us-west-2:123456789012:endpoint/GCM/MyApplication/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        }
    ]
}
```
For more information, see [Setting up an Amazon SNS platform endpoint for mobile notifications](https://docs.aws.amazon.com/sns/latest/dg/mobile-platform-endpoint.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [ListEndpointsByPlatformApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/list-endpoints-by-platform-application.html) in *AWS CLI Command Reference*.

## list-phone-numbers-opted-out

<a name="sns_ListPhoneNumbersOptedOut_cli_topic"></a>

The following code example shows how to use list-phone-numbers-opted-out.

AWS CLI
To list SMS message opt-outs
The following list-phone-numbers-opted-out example lists the phone numbers opted out of receiving SMS messages.

```
aws sns list-phone-numbers-opted-out
```
Output:

```
{
    "phoneNumbers": [
        "+15555550100"
    ]
}
```
For more information, see [Managing Amazon SNS phone numbers and subscriptions](https://docs.aws.amazon.com/sns/latest/dg/sms_manage.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [ListPhoneNumbersOptedOut](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/list-phone-numbers-opted-out.html) in *AWS CLI Command Reference*.

## list-platform-applications

<a name="sns_ListPlatformApplications_cli_topic"></a>

The following code example shows how to use list-platform-applications.

AWS CLI
To list platform applications
The following list-platform-applications example lists the platform applications for ADM and MPNS.

```
aws sns list-platform-applications
```
Output:

```
{
    "PlatformApplications": [
        {
            "PlatformApplicationArn": "arn:aws:sns:us-west-2:123456789012:app/ADM/MyApplication",
            "Attributes": {
                "SuccessFeedbackSampleRate": "100",
                "Enabled": "true"
            }
        },
        {
            "PlatformApplicationArn": "arn:aws:sns:us-west-2:123456789012:app/MPNS/MyOtherApplication",
            "Attributes": {
                "SuccessFeedbackSampleRate": "100",
                "Enabled": "true"
            }
        }
    ]
}
```
For more information, see [Sending mobile push notifications with Amazon SNS](https://docs.aws.amazon.com/sns/latest/dg/sns-mobile-application-as-subscriber.html) in the *Amazon Simple Notification Service Developer Guide*.
+  For API details, see [ListPlatformApplications](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/sns/list-platform-applications.html) in *AWS CLI Command Reference*.
