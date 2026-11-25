---
title: "Application Signals examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-signals_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Application Signals examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-signals-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-signals-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-signals-code-examples-11.md
---

# Application Signals examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-signals_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Application Signals examples using AWS CLI: tag-resource.

## tag-resource

<a name="application-signals_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To assigns one or more tags (key-value pairs) to the specified CloudWatch resource, such as a service level objective
The following tag-resource example assigns one or more tags (key-value pairs) to the specified CloudWatch resource, such as a service level objective.

```
aws application-signals tag-resource \
    --resource-arn {{"arn:aws:application-signals:us-west-2:123456789012:slo/SLOName"}} \
    --tags '{{{"Key":"test","Value":"value"}}}'
```
This command produces no output.
For more information, see [Application Signals](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Application-Monitoring-Sections.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-signals/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="application-signals_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove one or more tags from the specified resource
The following untag-resource example removes one or more tags from the specified resource.

```
aws application-signals untag-resource \
    --resource-arn {{"arn:aws:application-signals:us-west-2:123456789012:slo/SLOName"}} \
    --tag-keys {{"test"}}
```
This command produces no output.
For more information, see [Application Signals](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Application-Monitoring-Sections.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-signals/untag-resource.html) in *AWS CLI Command Reference*.

## update-service-level-objective

<a name="application-signals_UpdateServiceLevelObjective_cli_topic"></a>

The following code example shows how to use update-service-level-objective.

AWS CLI
To update an existing service level objective (SLO)
The following update-service-level-objective example updates an existing service level objective (SLO).

```
aws application-signals update-service-level-objective \
    --cli-input-json {{file://update-slo.json}}
```
Contents of update-slo.json:

```
{
    "Id": "arn:aws:application-signals:us-west-2:123456789012:slo/SLOName",
    "Goal": {
        "Interval": {
            "RollingInterval": {
                "DurationUnit": "DAY",
                "Duration": 7
            }
        },
        "AttainmentGoal": 90.0,
        "WarningThreshold": 50.0
    }
}
```
Output:
