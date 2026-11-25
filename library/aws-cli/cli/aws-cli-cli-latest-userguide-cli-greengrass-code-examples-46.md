---
title: "AWS IoT Greengrass examples using AWS CLI: update-logger-definition"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Greengrass examples using AWS CLI: update-logger-definition."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-45.md
---

# AWS IoT Greengrass examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Greengrass examples using AWS CLI: update-logger-definition.

## update-logger-definition

<a name="greengrass_UpdateLoggerDefinition_cli_topic"></a>

The following code example shows how to use update-logger-definition.

AWS CLI
To update a logger definition
The following update-logger-definition example changes the name of the specified logger definition. You can only update the name property of a logger definition.

```
aws greengrass update-logger-definition \
    --logger-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --name {{"LoggingConfigsForSensors"}}
```
This command produces no output.
For more information, see [Monitoring with AWS IoT Greengrass logs](https://docs.aws.amazon.com/greengrass/v1/developerguide/greengrass-logs-overview.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [UpdateLoggerDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/update-logger-definition.html) in *AWS CLI Command Reference*.

## update-resource-definition

<a name="greengrass_UpdateResourceDefinition_cli_topic"></a>

The following code example shows how to use update-resource-definition.

AWS CLI
To update the name for a resource definition
The following update-resource-definition example updates the name for the specified resource definition. If you want to change the details for the resource, use the create-resource-definition-version command to create a new version.

```
aws greengrass update-resource-definition \
    --resource-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --name {{GreengrassConnectorResources}}
```
This command produces no output.
For more information, see [Access local resources with Lambda functions and connectors](https://docs.aws.amazon.com/greengrass/v1/developerguide/access-local-resources.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [UpdateResourceDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/update-resource-definition.html) in *AWS CLI Command Reference*.

## update-subscription-definition

<a name="greengrass_UpdateSubscriptionDefinition_cli_topic"></a>

The following code example shows how to use update-subscription-definition.

AWS CLI
To update the name for a subscription definition
The following update-subscription-definition example updates the name for the specified subscription definition. If you want to change details for the subscription, use the create-subscription-definition-version command to create a new version.

```
aws greengrass update-subscription-definition \
    --subscription-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --name {{"ObsoleteSubscription"}}
```
This command produces no output.
For more information, see [Overview of the AWS IoT Greengrass group object model](https://docs.aws.amazon.com/greengrass/v1/developerguide/deployments.html#api-overview) in the *AWS IoT Greengrass Version 1 Developer Guide*.
+  For API details, see [UpdateSubscriptionDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/update-subscription-definition.html) in *AWS CLI Command Reference*.

## update-thing-runtime-configuration

<a name="greengrass_UpdateThingRuntimeConfiguration_cli_topic"></a>

The following code example shows how to use update-thing-runtime-configuration.

AWS CLI
To turn on telemetry in the runtime configuration of a Greengrass core
The following update-thing-runtime-configuration example updates the runtime configuration of a Greengrass core to turn on telemetry.

```
aws greengrass update-thing-runtime-configuration \
    --thing-name {{SampleGreengrassCore}} \
    --telemetry-configuration {\"Telemetry\":\"On\"}
```
This command produces no output.
For more information, see [Configuring telemetry settings](https://docs.aws.amazon.com/greengrass/latest/developerguide/telemetry.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [UpdateThingRuntimeConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/update-thing-runtime-configuration.html) in *AWS CLI Command Reference*.
