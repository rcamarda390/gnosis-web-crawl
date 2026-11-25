---
title: "Amazon Inspector examples using AWS CLI: start-assessment-run"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Inspector examples using AWS CLI: start-assessment-run."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-19.md
---

# Amazon Inspector examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Inspector examples using AWS CLI: start-assessment-run.

## start-assessment-run

<a name="inspector_StartAssessmentRun_cli_topic"></a>

The following code example shows how to use start-assessment-run.

AWS CLI
To start an assessment run
The following start-assessment-run example starts the assessment run named examplerun using the assessment template with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T.

```
aws inspector start-assessment-run \
    --assessment-run-name {{examplerun}} \
    --assessment-template-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T}}
```
Output:

```
{
    "assessmentRunArn": "arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T/run/0-jOoroxyY"
}
```
+  For API details, see [StartAssessmentRun](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/start-assessment-run.html) in *AWS CLI Command Reference*.

## stop-assessment-run

<a name="inspector_StopAssessmentRun_cli_topic"></a>

The following code example shows how to use stop-assessment-run.

AWS CLI
To stop an assessment run
The following stop-assessment-run example stops the assessment run with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T/run/0-jOoroxyY.

```
aws inspector stop-assessment-run \
    --assessment-run-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T/run/0-jOoroxyY}}
```
This command produces no output.
+  For API details, see [StopAssessmentRun](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/stop-assessment-run.html) in *AWS CLI Command Reference*.

## subscribe-to-event

<a name="inspector_SubscribeToEvent_cli_topic"></a>

The following code example shows how to use subscribe-to-event.

AWS CLI
To subscribe to an event
The following subscribe-to-event example enables the process of sending Amazon SNS notifications about the ASSESSMENT_RUN_COMPLETED event to the topic with the ARN of arn:aws:sns:us-west-2:123456789012:exampletopic.

```
aws inspector subscribe-to-event \
    --event {{ASSESSMENT_RUN_COMPLETED}} \
    --resource-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-7sbz2Kz0}} \
    --topic-arn {{arn:aws:sns:us-west-2:123456789012:exampletopic}}
```
This command produces no output.
+  For API details, see [SubscribeToEvent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/subscribe-to-event.html) in *AWS CLI Command Reference*.

## unsubscribe-from-event

<a name="inspector_UnsubscribeFromEvent_cli_topic"></a>

The following code example shows how to use unsubscribe-from-event.

AWS CLI
To unsubscribe from an event
The following unsubscribe-from-event example disables the process of sending Amazon SNS notifications about the ASSESSMENT_RUN_COMPLETED event to the topic with the ARN of arn:aws:sns:us-west-2:123456789012:exampletopic.

```
aws inspector unsubscribe-from-event \
    --event {{ASSESSMENT_RUN_COMPLETED}} \
    --resource-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-7sbz2Kz0}} \
    --topic-arn {{arn:aws:sns:us-west-2:123456789012:exampletopic}}
```
This command produces no output.
+  For API details, see [UnsubscribeFromEvent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/unsubscribe-from-event.html) in *AWS CLI Command Reference*.
