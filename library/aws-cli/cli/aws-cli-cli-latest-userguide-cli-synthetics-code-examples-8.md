---
title: "CloudWatch Synthetics examples using AWS CLI: stop-canary"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_synthetics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Synthetics examples using AWS CLI: stop-canary."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-synthetics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-synthetics-code-examples-7.md
---

# CloudWatch Synthetics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_synthetics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Synthetics examples using AWS CLI: stop-canary.

## stop-canary

<a name="synthetics_StopCanary_cli_topic"></a>

The following code example shows how to use stop-canary.

AWS CLI
To stop a canary
The following stop-canary example stops the canary named demo_canary.

```
aws synthetics stop-canary \
    --name {{demo_canary}}
```
This command produces no output.
For more information, see [Synthetic monitoring (canaries)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StopCanary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/synthetics/stop-canary.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="synthetics_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
Example 1: To assign a tag to the canary
The following tag-resource example assigns a tag to the canary named demo_canary.

```
aws synthetics tag-resource \
    --resource-arn {{arn:aws:synthetics:us-west-2:123456789012:canary:demo_canary}} \
    --tags {{blueprint=heartbeat}}
```
This command produces no output.
Example 2: To assign a tag to the group
The following tag-resource example assigns a tag to the group named demo_group.

```
aws synthetics tag-resource \
    --resource-arn {{arn:aws:synthetics:us-west-2:123456789012:group:example123}} \
    --tags {{team=Devops}}
```
This command produces no output.
For more information, see [Synthetic monitoring (canaries)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/synthetics/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="synthetics_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
Example 1: To remove a tag from the canary
The following untag-resource example removes a tag from the canary named demo_canary.

```
aws synthetics untag-resource \
    --resource-arn {{arn:aws:synthetics:us-west-2:123456789012:canary:demo_canary}} \
    --tag-keys {{blueprint}}
```
This command produces no output.
Example 2: To remove a tag from the group
The following untag-resource example assigns a removes a tag from the group named demo_group.

```
aws synthetics untag-resource \
    --resource-arn {{arn:aws:synthetics:us-west-2:123456789012:group:example123}} \
    --tag-keys {{team}}
```
This command produces no output.
For more information, see [Synthetic monitoring (canaries)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/synthetics/untag-resource.html) in *AWS CLI Command Reference*.

## update-canary

<a name="synthetics_UpdateCanary_cli_topic"></a>

The following code example shows how to use update-canary.

AWS CLI
To update a canary
The following update-canary example updates the configuration of a canary named demo_canary.

```
aws synthetics update-canary \
    --name {{demo_canary}} \
    --schedule Expression="rate(15 minutes)"
```
This command produces no output.
For more information, see [Synthetic monitoring (canaries)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [UpdateCanary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/synthetics/update-canary.html) in *AWS CLI Command Reference*.
