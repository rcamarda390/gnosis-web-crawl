---
title: "AWS IoT examples using AWS CLI: create-custom-metric"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: create-custom-metric."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-8.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: create-custom-metric.

## create-custom-metric

<a name="iot_CreateCustomMetric_cli_topic"></a>

The following code example shows how to use create-custom-metric.

AWS CLI
To create a custom metric published by your devices to Device Defender
The following create-custom-metric example creates a custom metric that measures battery percentage.

```
aws iot create-custom-metric \
    --metric-name {{"batteryPercentage"}} \
    --metric-type {{"number"}} \
    --display-name {{"Remaining battery percentage."}} \
    --client-request-token {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "metricName": "batteryPercentage",
    "metricArn": "arn:aws:iot:us-west-2:1234564789012:custommetric/batteryPercentage"
}
```
For more information, see [Custom metrics](https://docs.aws.amazon.com/iot/latest/developerguide/dd-detect-custom-metrics.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [CreateCustomMetric](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/create-custom-metric.html) in *AWS CLI Command Reference*.

## create-dimension

<a name="iot_CreateDimension_cli_topic"></a>

The following code example shows how to use create-dimension.

AWS CLI
To create a dimension
The following create-dimension example creates a dimension with a single topic filter called TopicFilterForAuthMessages.

```
aws iot create-dimension \
    --name {{TopicFilterForAuthMessages}} \
    --type {{TOPIC_FILTER}} \
    --string-values {{device/+/auth}}
```
Output:

```
{
    "name": "TopicFilterForAuthMessages",
    "arn": "arn:aws:iot:us-west-2:123456789012:dimension/TopicFilterForAuthMessages"
}
```
For more information, see [Detect Commands](https://docs.aws.amazon.com/iot/latest/developerguide/DetectCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [CreateDimension](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/create-dimension.html) in *AWS CLI Command Reference*.

## create-domain-configuration

<a name="iot_CreateDomainConfiguration_cli_topic"></a>

The following code example shows how to use create-domain-configuration.

AWS CLI
To create a domain configuration
The following create-domain-configuration example creates an AWS-managed domain configuration with a service type of DATA.

```
aws iot create-domain-configuration \
    --domain-configuration-name {{"additionalDataDomain"}} \
    --service-type {{"DATA"}}
```
Output:

```
{
    "domainConfigurationName": "additionalDataDomain",
    "domainConfigurationArn": "arn:aws:iot:us-west-2:123456789012:domainconfiguration/additionalDataDomain/dikMh"
}
```
For more information, see [Configurable Endpoints](https://docs.aws.amazon.com/iot/latest/developerguide/iot-custom-endpoints-configurable-aws.html) in the *AWS IoT Developer Guide*.
+  For API details, see [CreateDomainConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/create-domain-configuration.html) in *AWS CLI Command Reference*.
