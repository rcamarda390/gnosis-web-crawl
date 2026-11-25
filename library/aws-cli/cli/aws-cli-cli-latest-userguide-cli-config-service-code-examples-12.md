---
title: "AWS Config examples using AWS CLI: start-config-rules-evaluation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Config examples using AWS CLI: start-config-rules-evaluation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-13.md
---

# AWS Config examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Config examples using AWS CLI: start-config-rules-evaluation.

## start-config-rules-evaluation

<a name="config-service_StartConfigRulesEvaluation_cli_topic"></a>

The following code example shows how to use start-config-rules-evaluation.

AWS CLI
To run an on-demand evaluation for AWS Config rules
The following start-config-rules-evaluation example starts an evaluation for two AWS managed rules.

```
aws configservice start-config-rules-evaluation \
    --config-rule-names {{s3-bucket-versioning-enabled}} {{cloudtrail-enabled}}
```
This command produces no output.
For more information, see [Evaluating Your Resources with AWS Config Rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluating-your-resources.html) in the *AWS Config Developer Guide*.
+  For API details, see [StartConfigRulesEvaluation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/start-config-rules-evaluation.html) in *AWS CLI Command Reference*.

## start-configuration-recorder

<a name="config-service_StartConfigurationRecorder_cli_topic"></a>

The following code example shows how to use start-configuration-recorder.

AWS CLI
To start the configuration recorder
The following start-configuration-recorder example starts the default configuration recorder.

```
aws configservice start-configuration-recorder \
    --configuration-recorder-name {{default}}
```
This command produces no output. To verify that AWS Config is recording your resources, run the get-status command.
For more information, see [Working with the configuration recorder](https://docs.aws.amazon.com/config/latest/developerguide/stop-start-recorder.html) in the *AWS Config Developer Guide*.
+  For API details, see [StartConfigurationRecorder](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/start-configuration-recorder.html) in *AWS CLI Command Reference*.

## stop-configuration-recorder

<a name="config-service_StopConfigurationRecorder_cli_topic"></a>

The following code example shows how to use stop-configuration-recorder.

AWS CLI
To stop the configuration recorder
The following stop-configuration-recorder example stops the default configuration recorder.

```
aws configservice stop-configuration-recorder \
    --configuration-recorder-name {{default}}
```
This command produces no output. To verify that AWS Config is not recording your resources, run the get-status command.
For more information, see [Working with the configuration recorder](https://docs.aws.amazon.com/config/latest/developerguide/stop-start-recorder.html) in the *AWS Config Developer Guide*.
+  For API details, see [StopConfigurationRecorder](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/stop-configuration-recorder.html) in *AWS CLI Command Reference*.
