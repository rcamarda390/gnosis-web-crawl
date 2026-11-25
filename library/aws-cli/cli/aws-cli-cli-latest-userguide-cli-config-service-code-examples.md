---
title: "AWS Config examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Config examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-2.md
---

# AWS Config examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Config examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS Config.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## delete-config-rule

<a name="config-service_DeleteConfigRule_cli_topic"></a>

The following code example shows how to use delete-config-rule.

AWS CLI
To delete an AWS Config rule
The following delete-config-rule example deletes an AWS Config rule named MyConfigRule.

```
aws configservice delete-config-rule \
    --config-rule-name {{MyConfigRule}}
```
This command produces no output.
For more information, see [Deleting AWS Config Rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_delete-rules.html) in the *AWS Config Developer Guide*.
+  For API details, see [DeleteConfigRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/delete-config-rule.html) in *AWS CLI Command Reference*.

## delete-delivery-channel

<a name="config-service_DeleteDeliveryChannel_cli_topic"></a>

The following code example shows how to use delete-delivery-channel.

AWS CLI
To delete a delivery channel
The following delete-delivery-channel example deletes the default delivery channel.

```
aws configservice delete-delivery-channel \
    --delivery-channel-name {{default}}
```
This command produces no output.
For more information, see [Working with the Delivery Channel](https://docs.aws.amazon.com/config/latest/developerguide/manage-delivery-channel.html) in the *AWS Config Developer Guide*.
+  For API details, see [DeleteDeliveryChannel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/delete-delivery-channel.html) in *AWS CLI Command Reference*.

## delete-evaluation-results

<a name="config-service_DeleteEvaluationResults_cli_topic"></a>

The following code example shows how to use delete-evaluation-results.

AWS CLI
To manually delete evaluation results
The following delete-evaluation-results example deletes the current evaluation results for the AWS managed rule s3-bucket-versioning-enabled.

```
aws configservice delete-evaluation-results \
    --config-rule-name {{s3-bucket-versioning-enabled}}
```
This command produces no output.
For more information, see [Evaluating Your Resources with AWS Config Rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluating-your-resources.html) in the *AWS Config Developer Guide*.
+  For API details, see [DeleteEvaluationResults](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/delete-evaluation-results.html) in *AWS CLI Command Reference*.

## deliver-config-snapshot

<a name="config-service_DeliverConfigSnapshot_cli_topic"></a>

The following code example shows how to use deliver-config-snapshot.

AWS CLI
To deliver a configuration snapshot
The following deliver-config-snapshot example delivers a configuration snapshot to the Amazon S3 bucket that belongs to the default delivery channel.

```
aws configservice deliver-config-snapshot \
    --delivery-channel-name {{default}}
```
Output:

```
{
    "configSnapshotId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Delivering Configuration Snapshots to an Amazon S3 Bucket](https://docs.aws.amazon.com/config/latest/developerguide/deliver-snapshot-cli.html) in the *AWS Config Developer Guide*.
+  For API details, see [DeliverConfigSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/deliver-config-snapshot.html) in *AWS CLI Command Reference*.
