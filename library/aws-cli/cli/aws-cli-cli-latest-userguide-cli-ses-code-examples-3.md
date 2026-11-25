---
title: "Amazon SES examples using AWS CLI: get-send-quota"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SES examples using AWS CLI: get-send-quota."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples-4.md
---

# Amazon SES examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SES examples using AWS CLI: get-send-quota.

## get-send-quota

<a name="ses_GetSendQuota_cli_topic"></a>

The following code example shows how to use get-send-quota.

AWS CLI
To get your Amazon SES sending limits
The following get-send-quota example returns your Amazon SES sending limits.

```
aws ses get-send-quota
```
Output:

```
{
    "Max24HourSend": 200.0,
    "SentLast24Hours": 1.0,
    "MaxSendRate": 1.0
}
```
Max24HourSend is your sending quota, which is the maximum number of emails that you can send in a 24-hour period. The sending quota reflects a rolling time period. Every time you try to send an email, Amazon SES checks how many emails you sent in the previous 24 hours. As long as the total number of emails that you have sent is less than your quota, your send request will be accepted and your email will be sent.
SentLast24Hours is the number of emails that you have sent in the previous 24 hours.
MaxSendRate is the maximum number of emails that you can send per second.
Note that sending limits are based on recipients rather than on messages. For example, an email that has 10 recipients counts as 10 against your sending quota.
For more information, see [Managing your Amazon SES sending limits](https://docs.aws.amazon.com/ses/latest/dg/manage-sending-quotas.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [GetSendQuota](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/get-send-quota.html) in *AWS CLI Command Reference*.

## get-send-statistics

<a name="ses_GetSendStatistics_cli_topic"></a>

The following code example shows how to use get-send-statistics.

AWS CLI
To get your Amazon SES sending statistics
The following get-send-statistics example returns your Amazon SES sending statistics.

```
aws ses get-send-statistics
```
Output:

```
{
    "SendDataPoints": [
        {
            "Complaints": 0,
            "Timestamp": "2013-06-12T19:32:00Z",
            "DeliveryAttempts": 2,
            "Bounces": 0,
            "Rejects": 0
        },
        {
            "Complaints": 0,
            "Timestamp": "2013-06-12T00:47:00Z",
            "DeliveryAttempts": 1,
            "Bounces": 0,
            "Rejects": 0
        }
    ]
}
```
The result is a list of data points, representing the last two weeks of sending activity. Each data point in the list contains statistics for a 15-minute interval.
In this example, there are only two data points because the only emails that the user sent in the last two weeks fell within two 15-minute intervals.
For more information, see [Monitoring your Amazon SES sending activity](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [GetSendStatistics](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/get-send-statistics.html) in *AWS CLI Command Reference*.

## list-identities

<a name="ses_ListIdentities_cli_topic"></a>

The following code example shows how to use list-identities.

AWS CLI
To list all identities (email addresses and domains) for a specific AWS account
The following list-identities example lists all identities that have been submitted for verification with Amazon SES.

```
aws ses list-identities
```
Output:

```
{
    "Identities": [
        "user@example.com",
        "example.com"
    ]
}
```
The list that is returned contains all identities regardless of verification status (verified, pending verification, failure, etc.).
In this example, email addresses *and* domains are returned because we did not specify the identity-type parameter.
For more information, see [Verified identities in Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/verify-addresses-and-domains.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [ListIdentities](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/list-identities.html) in *AWS CLI Command Reference*.
