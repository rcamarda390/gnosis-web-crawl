---
title: "Shield examples using AWS CLI: list-attacks"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_shield_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Shield examples using AWS CLI: list-attacks."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-shield-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-shield-code-examples-5.md
---

# Shield examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_shield_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Shield examples using AWS CLI: list-attacks.

## list-attacks

<a name="shield_ListAttacks_cli_topic"></a>

The following code example shows how to use list-attacks.

AWS CLI
To retrieve attack summaries from AWS Shield Advanced
The following list-attacks example retrieves summaries of attacks for the specified AWS CloudFront distribution during the specified time period. The response includes attack IDs that you can provide to the describe-attack command for detailed information on an attack.

```
aws shield list-attacks \
    --resource-arns {{arn:aws:cloudfront::12345678910:distribution/E1PXMP22ZVFAOR}} \
    --start-time {{FromInclusive=1529280000,ToExclusive=1529300000}}
```
Output:

```
{
    "AttackSummaries": [
        {
            "AttackId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "ResourceArn": "arn:aws:cloudfront::123456789012:distribution/E1PXMP22ZVFAOR",
            "StartTime": 1529280000.0,
            "EndTime": 1529449200.0,
            "AttackVectors": [
                {
                    "VectorType": "SYN_FLOOD"
                }
            ]
        }
    ]
}
```
For more information, see [Reviewing DDoS Incidents](https://docs.aws.amazon.com/waf/latest/developerguide/using-ddos-reports.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [ListAttacks](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/list-attacks.html) in *AWS CLI Command Reference*.

## list-protections

<a name="shield_ListProtections_cli_topic"></a>

The following code example shows how to use list-protections.

AWS CLI
To retrieve protection summaries from AWS Shield Advanced
The following list-protections example retrieves summaries of the protections that are enabled for the account.

```
aws shield list-protections
```
Output:

```
{
    "Protections": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Name": "Protection for CloudFront distribution",
            "ResourceArn": "arn:aws:cloudfront::123456789012:distribution/E198WC25FXOWY8"
        }
    ]
}
```
For more information, see [Specify Your Resources to Protect](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-choose-resources.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [ListProtections](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/list-protections.html) in *AWS CLI Command Reference*.

## update-emergency-contact-settings

<a name="shield_UpdateEmergencyContactSettings_cli_topic"></a>

The following code example shows how to use update-emergency-contact-settings.

AWS CLI
To define the emergency e-mail addresses that are on file with the DRT
The following update-emergency-contact-settings example defines two e-mail addresses that the DRT should contact when it's responding to a suspected attack.

```
aws shield update-emergency-contact-settings \
    --emergency-contact-list {{EmailAddress=ops@example.com}} {{EmailAddress=ddos-notifications@example.com}}
```
This command produces no output.
For more information, see [How AWS Shield Works](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateEmergencyContactSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/update-emergency-contact-settings.html) in *AWS CLI Command Reference*.

## update-subscription

<a name="shield_UpdateSubscription_cli_topic"></a>

The following code example shows how to use update-subscription.

AWS CLI
To modify the account's AWS Shield Advanced subscription
The following update-subscription example enables auto-renewal of the AWS Shield Advanced subscription for the account.

```
aws shield update-subscription \
    --auto-renew {{ENABLED}}
```
This command produces no output.
For more information, see [How AWS Shield Works](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/update-subscription.html) in *AWS CLI Command Reference*.
