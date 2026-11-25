---
title: "Amazon SES examples using AWS CLI: set-identity-notification-topic"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SES examples using AWS CLI: set-identity-notification-topic."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples-7.md
---

# Amazon SES examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SES examples using AWS CLI: set-identity-notification-topic.

## set-identity-notification-topic

<a name="ses_SetIdentityNotificationTopic_cli_topic"></a>

The following code example shows how to use set-identity-notification-topic.

AWS CLI
To set the Amazon SNS topic to which Amazon SES will publish bounce, complaint, and/or delivery notifications for a verified identity
The following set-identity-notification-topic example specifies the Amazon SNS topic to which a verified email address will receive bounce notifications.

```
aws ses set-identity-notification-topic \
    --identity {{user@example.com}} \
    --notification-type {{Bounce}} \
    --sns-topic {{arn:aws:sns:us-west-2:EXAMPLE65304:MyTopic}}
```
This command produces no output.
For more information, see [Configuring Amazon SNS notifications for Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/configure-sns-notifications.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [SetIdentityNotificationTopic](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/set-identity-notification-topic.html) in *AWS CLI Command Reference*.

## verify-domain-dkim

<a name="ses_VerifyDomainDkim_cli_topic"></a>

The following code example shows how to use verify-domain-dkim.

AWS CLI
To generate a verified domain's DKIM tokens for DKIM signing with Amazon SES
The following verify-domain-dkim example generates DKIM tokens for a domain that has been verified with Amazon SES.

```
aws ses verify-domain-dkim \
    --domain {{example.com}}
```
Output:

```
{
    "DkimTokens": [
        "EXAMPLEq76owjnks3lnluwg65scbemvw",
        "EXAMPLEi3dnsj67hstzaj673klariwx2",
        "EXAMPLEwfbtcukvimehexktmdtaz6naj"
    ]
}
```
To set up DKIM, you must use the returned DKIM tokens to update your domain's DNS settings with CNAME records that point to DKIM public keys hosted by Amazon SES. For more information, see [Easy DKIM in Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/send-email-authentication-dkim-easy.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [VerifyDomainDkim](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/verify-domain-dkim.html) in *AWS CLI Command Reference*.

## verify-domain-identity

<a name="ses_VerifyDomainIdentity_cli_topic"></a>

The following code example shows how to use verify-domain-identity.

AWS CLI
To verify a domain with Amazon SES
The following verify-domain-identity example verifies a domain.

```
aws ses verify-domain-identity \
    --domain {{example.com}}
```
Output:

```
{
    "VerificationToken": "eoEmxw+YaYhb3h3iVJHuXMJXqeu1q1/wwmvjuEXAMPLE"
}
```
To complete domain verification, you must add a TXT record with the returned verification token to your domain's DNS settings. For more information, see [Creating and verifying identities in Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [VerifyDomainIdentity](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/verify-domain-identity.html) in *AWS CLI Command Reference*.
