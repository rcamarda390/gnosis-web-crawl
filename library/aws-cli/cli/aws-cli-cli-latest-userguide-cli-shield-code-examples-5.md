---
title: "Shield examples using AWS CLI: describe-subscription"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_shield_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Shield examples using AWS CLI: describe-subscription."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-shield-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-shield-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-shield-code-examples-6.md
---

# Shield examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_shield_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Shield examples using AWS CLI: describe-subscription.

## describe-subscription

<a name="shield_DescribeSubscription_cli_topic"></a>

The following code example shows how to use describe-subscription.

AWS CLI
To retrieve the details of the AWS Shield Advanced protection for the account
The following describe-subscription example displays details about the Shield Advanced protection provided for the account.

```
aws shield describe-subscription
```
Output:

```
{
    "Subscription": {
        "StartTime": 1534368978.0,
        "EndTime": 1597613778.0,
        "TimeCommitmentInSeconds": 63244800,
        "AutoRenew": "ENABLED",
        "Limits": [
            {
                "Type": "GLOBAL_ACCELERATOR",
                "Max": 1000
            },
            {
                "Type": "ROUTE53_HOSTED_ZONE",
                "Max": 1000
            },
            {
                "Type": "CF_DISTRIBUTION",
                "Max": 1000
            },
            {
                "Type": "ELB_LOAD_BALANCER",
                "Max": 1000
            },
            {
                "Type": "EC2_ELASTIC_IP_ALLOCATION",
                "Max": 1000
            }
        ]
    }
}
```
For more information, see [How AWS Shield Works](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [DescribeSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/describe-subscription.html) in *AWS CLI Command Reference*.

## disassociate-drt-log-bucket

<a name="shield_DisassociateDrtLogBucket_cli_topic"></a>

The following code example shows how to use disassociate-drt-log-bucket.

AWS CLI
To remove the authorization for DRT to access an Amazon S3 bucket on your behalf
The following disassociate-drt-log-bucket example removes the association between the DRT and the specified S3 bucket. After this command completes, the DRT can no longer access the bucket on behalf of the account.

```
aws shield disassociate-drt-log-bucket \
    --log-bucket {{flow-logs-for-website-lb}}
```
This command produces no output.
For more information, see [Authorize the DDoS Response Team](https://docs.aws.amazon.com/waf/latest/developerguide/authorize-DRT.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [DisassociateDrtLogBucket](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/disassociate-drt-log-bucket.html) in *AWS CLI Command Reference*.

## disassociate-drt-role

<a name="shield_DisassociateDrtRole_cli_topic"></a>

The following code example shows how to use disassociate-drt-role.

AWS CLI
To remove the authorization for DRT to mitigate potential attacks on your behalf
The following disassociate-drt-role example removes the association between the DRT and the account. After this call, the DRT can no longer access or manage your account.

```
aws shield disassociate-drt-role
```
This command produces no output.
For more information, see [Authorize the DDoS Response Team](https://docs.aws.amazon.com/waf/latest/developerguide/authorize-DRT.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [DisassociateDrtRole](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/disassociate-drt-role.html) in *AWS CLI Command Reference*.

## get-subscription-state

<a name="shield_GetSubscriptionState_cli_topic"></a>

The following code example shows how to use get-subscription-state.

AWS CLI
To retrieve the current state of the account's AWS Shield Advanced subscription
The following get-subscription-state example retrieves the state of the Shield Advanced protection for the account.

```
aws shield get-subscription-state
```
Output:

```
{
    "SubscriptionState": "ACTIVE"
}
```
For more information, see [How AWS Shield Works](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html) in the *AWS Shield Advanced Developer Guide*.
+  For API details, see [GetSubscriptionState](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/shield/get-subscription-state.html) in *AWS CLI Command Reference*.
