---
title: "Shield examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_shield_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Shield examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-shield-code-examples-2.md
---

# Shield examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_shield_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Shield examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Shield.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## associate-drt-log-bucket

<a name="shield_AssociateDrtLogBucket_cli_topic"></a>

The following code example shows how to use associate-drt-log-bucket.

AWS CLI
To authorize the DRT to access an Amazon S3 bucket
The following associate-drt-log-bucket example creates an association between the DRT and the specified S3 bucket. This permits the DRT to access the bucket on behalf of the account.

```
aws shield associate-drt-log-bucket \
    --log-bucket {{flow-logs-for-website-lb}}
```
This command produces no output.
For more information, see [Authorize the DDoS Response Team](https://docs.aws.amazon.com/waf/latest/developerguide/authorize-DRT.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [AssociateDrtLogBucket](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/associate-drt-log-bucket.html) in *AWS CLI Command Reference*.

## associate-drt-role

<a name="shield_AssociateDrtRole_cli_topic"></a>

The following code example shows how to use associate-drt-role.

AWS CLI
To authorize the DRT to mitigate potential attacks on your behalf
The following associate-drt-role example creates an association between the DRT and the specified role. The DRT can use the role to access and manage the account.

```
aws shield associate-drt-role \
    --role-arn {{arn:aws:iam::123456789012:role/service-role/DrtRole}}
```
This command produces no output.
For more information, see [Authorize the DDoS Response Team](https://docs.aws.amazon.com/waf/latest/developerguide/authorize-DRT.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [AssociateDrtRole](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/associate-drt-role.html) in *AWS CLI Command Reference*.

## create-protection

<a name="shield_CreateProtection_cli_topic"></a>

The following code example shows how to use create-protection.

AWS CLI
To enable AWS Shield Advanced protection for a single AWS resource
The following create-protection example enables Shield Advanced protection for the specified AWS CloudFront distribution.

```
aws shield create-protection \
    --name {{"Protection for CloudFront distribution"}} \
    --resource-arn {{arn:aws:cloudfront::123456789012:distribution/E198WC25FXOWY8}}
```
Output:

```
{
    "ProtectionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Specify Your Resources to Protect](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-choose-resources.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [CreateProtection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/create-protection.html) in *AWS CLI Command Reference*.

## create-subscription

<a name="shield_CreateSubscription_cli_topic"></a>

The following code example shows how to use create-subscription.

AWS CLI
To enable AWS Shield Advanced protection for an account
The following create-subscription example enables Shield Advanced protection for the account.

```
aws shield create-subscription
```
This command produces no output.
For more information, see [Getting Started with AWS Shield Advanced](https://docs.aws.amazon.com/waf/latest/developerguide/getting-started-ddos.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [CreateSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/create-subscription.html) in *AWS CLI Command Reference*.
