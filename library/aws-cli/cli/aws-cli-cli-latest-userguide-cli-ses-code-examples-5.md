---
title: "Amazon SES examples using AWS CLI: send-raw-email (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SES examples using AWS CLI: send-raw-email (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples-6.md
---

# Amazon SES examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SES examples using AWS CLI: send-raw-email (cont. 1).

## send-raw-email (cont. 1)

```
{
    "MessageId": "EXAMPLEf3f73d99b-c63fb06f-d263-41f8-a0fb-d0dc67d56c07-000000"
}
```
Replace sender@example.com and recipient@example.com with the addresses you want to use. Note that the sender's email address must be verified with Amazon SES. Until you are granted production access to Amazon SES, you must also verify the email address of the recipient unless the recipient is the Amazon SES mailbox simulator. For more information on verification, see [Verified identities in Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/verify-addresses-and-domains.html) in the *Amazon Simple Email Service Developer Guide*.
The Message ID in the output indicates that the call to send-raw-email was successful.
If you don't receive the email, check your Junk box.
For more information, see [Sending raw email using the Amazon SES API v2](https://docs.aws.amazon.com/ses/latest/dg/send-email-raw.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [SendRawEmail](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/send-raw-email.html) in *AWS CLI Command Reference*.

## set-identity-dkim-enabled

<a name="ses_SetIdentityDkimEnabled_cli_topic"></a>

The following code example shows how to use set-identity-dkim-enabled.

AWS CLI
To enable or disable Easy DKIM for an Amazon SES verified identity
The following set-identity-dkim-enabled example disables DKIM for a verified email address.

```
aws ses set-identity-dkim-enabled \
    --identity {{user@example.com}} \
    --no-dkim-enabled
```
This command produces no output.
For more information, see [Easy DKIM in Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-easy.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [SetIdentityDkimEnabled](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/set-identity-dkim-enabled.html) in *AWS CLI Command Reference*.

## set-identity-feedback-forwarding-enabled

<a name="ses_SetIdentityFeedbackForwardingEnabled_cli_topic"></a>

The following code example shows how to use set-identity-feedback-forwarding-enabled.

AWS CLI
To enable or disable bounce and complaint email feedback forwarding for an Amazon SES verified identity
The following set-identity-feedback-forwarding-enabled example enables a verified email address to receive bounce and complaint notifications by email.

```
aws ses set-identity-feedback-forwarding-enabled \
    --identity {{user@example.com}} \
    --forwarding-enabled
```
This command produces no output.
You are required to receive bounce and complaint notifications via either Amazon SNS or email feedback forwarding, so you can only disable email feedback forwarding if you select an Amazon SNS topic for both bounce and complaint notifications.
For more information, see [Receiving Amazon SES notifications through email](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity-using-notifications-email.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [SetIdentityFeedbackForwardingEnabled](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/set-identity-feedback-forwarding-enabled.html) in *AWS CLI Command Reference*.
