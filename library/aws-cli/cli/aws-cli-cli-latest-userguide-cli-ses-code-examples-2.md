---
title: "Amazon SES examples using AWS CLI: get-identity-notification-attributes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon SES examples using AWS CLI: get-identity-notification-attributes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ses-code-examples-3.md
---

# Amazon SES examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ses_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon SES examples using AWS CLI: get-identity-notification-attributes.

## get-identity-notification-attributes

<a name="ses_GetIdentityNotificationAttributes_cli_topic"></a>

The following code example shows how to use get-identity-notification-attributes.

AWS CLI
To get the Amazon SES notification attributes for a list of identities
The following get-identity-notification-attributes example retrieves the Amazon SES notification attributes for a list of identities.

```
aws ses get-identity-notification-attributes \
    --identities {{"user1@example.com"}} {{"user2@example.com"}}
```
Output:

```
{
    "NotificationAttributes": {
        "user1@example.com": {
            "ForwardingEnabled": false,
            "ComplaintTopic": "arn:aws:sns:us-west-2:EXAMPLE65304:MyTopic",
            "BounceTopic": "arn:aws:sns:us-west-2:EXAMPLE65304:MyTopic",
            "DeliveryTopic": "arn:aws:sns:us-west-2:EXAMPLE65304:MyTopic"
        },
        "user2@example.com": {
            "ForwardingEnabled": true
        }
    }
}
```
This command returns the status of email feedback forwarding and, if applicable, the Amazon Resource Names (ARNs) of the Amazon SNS topics that bounce, complaint, and delivery notifications are sent to.
If you call this command with an identity that you have never submitted for verification, that identity won't appear in the output.
For more information, see [Setting up event notifications for Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/monitor-sending-activity-using-notifications.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [GetIdentityNotificationAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/get-identity-notification-attributes.html) in *AWS CLI Command Reference*.

## get-identity-verification-attributes

<a name="ses_GetIdentityVerificationAttributes_cli_topic"></a>

The following code example shows how to use get-identity-verification-attributes.

AWS CLI
To get the Amazon SES verification status for a list of identities
The following get-identity-verification-attributes example retrieves the Amazon SES verification status for a list of identities.

```
aws ses get-identity-verification-attributes \
    --identities {{"user1@example.com"}} {{"user2@example.com"}}
```
Output:

```
{
    "VerificationAttributes": {
        "user1@example.com": {
            "VerificationStatus": "Success"
        },
        "user2@example.com": {
            "VerificationStatus": "Pending"
        }
    }
}
```
If you call this command with an identity that you have never submitted for verification, that identity won't appear in the output.
For more information, see [Verified identities in Amazon SES](https://docs.aws.amazon.com/ses/latest/dg/verify-addresses-and-domains.html) in the *Amazon Simple Email Service Developer Guide*.
+  For API details, see [GetIdentityVerificationAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ses/get-identity-verification-attributes.html) in *AWS CLI Command Reference*.
