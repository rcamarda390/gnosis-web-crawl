---
title: "CloudWatch Observability Admin examples using AWS CLI: list-resource-telemetry-for-organization"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_observabilityadmin_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Observability Admin examples using AWS CLI: list-resource-telemetry-for-organization."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-observabilityadmin-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-observabilityadmin-code-examples-3.md
---

# CloudWatch Observability Admin examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_observabilityadmin_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Observability Admin examples using AWS CLI: list-resource-telemetry-for-organization.

## list-resource-telemetry-for-organization

<a name="observabilityadmin_ListResourceTelemetryForOrganization_cli_topic"></a>

The following code example shows how to use list-resource-telemetry-for-organization.

AWS CLI
To retrieve the telemetry configurations for the organization
The following list-resource-telemetry-for-organization example returns a list of telemetry configurations in the organization for AWS resources supported by telemetry config.

```
aws observabilityadmin list-resource-telemetry-for-organization \
    --resource-types  {{AWS::EC2::Instance}}
```
Output:

```
{
    "TelemetryConfigurations": [
        {
            "AccountIdentifier": "123456789111",
            "TelemetryConfigurationState": {
                "Logs": "NotApplicable",
                "Metrics": "Disabled",
                "Traces": "NotApplicable"
            },
            "ResourceType": "AWS::EC2::Instance",
            "ResourceIdentifier": "i-a166400b",
            "ResourceTags": {
                "Name": "dev"
            },
            "LastUpdateTimeStamp": 1733168548521
        },
        {
            "AccountIdentifier": "123456789222",
            "TelemetryConfigurationState": {
                "Logs": "NotApplicable",
                "Metrics": "Disabled",
                "Traces": "NotApplicable"
            },
            "ResourceType": "AWS::EC2::Instance",
            "ResourceIdentifier": "i-b188560f",
            "ResourceTags": {
                "Name": "apache"
            },
            "LastUpdateTimeStamp": 1732744260182
        }
    ]
}
```
For more information, see [Auditing CloudWatch telemetry configurations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/telemetry-config-cloudwatch.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [ListResourceTelemetryForOrganization](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/observabilityadmin/list-resource-telemetry-for-organization.html) in *AWS CLI Command Reference*.

## list-resource-telemetry

<a name="observabilityadmin_ListResourceTelemetry_cli_topic"></a>

The following code example shows how to use list-resource-telemetry.

AWS CLI
To retrieve the telemetry configurations for the account
The following list-resource-telemetry example returns a list of telemetry configurations for AWS resources supported by telemetry config in the specified account.

```
aws observabilityadmin list-resource-telemetry \
    --resource-types  {{AWS::EC2::Instance}}
```
Output:

```
{
    "TelemetryConfigurations": [
        {
            "AccountIdentifier": "123456789012",
            "TelemetryConfigurationState": {
                "Logs": "NotApplicable",
                "Metrics": "Disabled",
                "Traces": "NotApplicable"
            },
            "ResourceType": "AWS::EC2::Instance",
            "ResourceIdentifier": "i-0e979d278b040f856",
            "ResourceTags": {
                "Name": "apache"
            },
            "LastUpdateTimeStamp": 1732744260182
        }
    ]
}
```
For more information, see [Auditing CloudWatch telemetry configurations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/telemetry-config-cloudwatch.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [ListResourceTelemetry](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/observabilityadmin/list-resource-telemetry.html) in *AWS CLI Command Reference*.
