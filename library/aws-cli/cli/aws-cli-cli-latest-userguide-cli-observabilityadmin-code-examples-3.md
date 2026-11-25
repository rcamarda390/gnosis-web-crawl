---
title: "CloudWatch Observability Admin examples using AWS CLI: start-telemetry-evaluation-for-organization"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_observabilityadmin_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Observability Admin examples using AWS CLI: start-telemetry-evaluation-for-organization."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-observabilityadmin-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-observabilityadmin-code-examples-2.md
---

# CloudWatch Observability Admin examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_observabilityadmin_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Observability Admin examples using AWS CLI: start-telemetry-evaluation-for-organization.

## start-telemetry-evaluation-for-organization

<a name="observabilityadmin_StartTelemetryEvaluationForOrganization_cli_topic"></a>

The following code example shows how to use start-telemetry-evaluation-for-organization.

AWS CLI
To enable the telemetry config feature
The following start-telemetry-evaluation-for-organization example enables the telemetry config feature for the organization.

```
aws observabilityadmin start-telemetry-evaluation-for-organization
```
This command produces no output.
For more information, see [Turning on CloudWatch telemetry auditing](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/telemetry-config-turn-on.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StartTelemetryEvaluationForOrganization](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/observabilityadmin/start-telemetry-evaluation-for-organization.html) in *AWS CLI Command Reference*.

## start-telemetry-evaluation

<a name="observabilityadmin_StartTelemetryEvaluation_cli_topic"></a>

The following code example shows how to use start-telemetry-evaluation.

AWS CLI
To enable the telemetry config feature
The following start-telemetry-evaluation example enables the telemetry config feature in the specified account.

```
aws observabilityadmin start-telemetry-evaluation
```
This command produces no output.
For more information, see [Turning on CloudWatch telemetry auditing](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/telemetry-config-turn-on.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StartTelemetryEvaluation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/observabilityadmin/start-telemetry-evaluation.html) in *AWS CLI Command Reference*.

## stop-telemetry-evaluation-for-organization

<a name="observabilityadmin_StopTelemetryEvaluationForOrganization_cli_topic"></a>

The following code example shows how to use stop-telemetry-evaluation-for-organization.

AWS CLI
To disable the telemetry config feature
The following stop-telemetry-evaluation-for-organization example disables the telemetry config feature for the organization.

```
aws observabilityadmin stop-telemetry-evaluation-for-organization
```
This command produces no output.
For more information, see [Turning off CloudWatch telemetry auditing](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/telemetry-config-turn-off.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StopTelemetryEvaluationForOrganization](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/observabilityadmin/stop-telemetry-evaluation-for-organization.html) in *AWS CLI Command Reference*.

## stop-telemetry-evaluation

<a name="observabilityadmin_StopTelemetryEvaluation_cli_topic"></a>

The following code example shows how to use stop-telemetry-evaluation.

AWS CLI
To disable the telemetry config feature
The following stop-telemetry-evaluation example disables the telemetry config feature in the specified account.

```
aws observabilityadmin stop-telemetry-evaluation
```
This command produces no output.
For more information, see [Turning off CloudWatch telemetry auditing](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/telemetry-config-turn-off.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StopTelemetryEvaluation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/observabilityadmin/stop-telemetry-evaluation.html) in *AWS CLI Command Reference*.
