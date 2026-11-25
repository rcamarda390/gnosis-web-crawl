---
title: "AWS IoT Greengrass examples using AWS CLI: delete-function-definition"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Greengrass examples using AWS CLI: delete-function-definition."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-18.md
---

# AWS IoT Greengrass examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Greengrass examples using AWS CLI: delete-function-definition.

## delete-function-definition

<a name="greengrass_DeleteFunctionDefinition_cli_topic"></a>

The following code example shows how to use delete-function-definition.

AWS CLI
To delete a function definition
The following delete-function-definition example deletes the specified Greengrass function definition. If you delete a function definition that is used by a group, that group can't be deployed successfully.

```
aws greengrass delete-function-definition \
    --function-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Run Lambda functions on the AWS IoT Greengrass core](https://docs.aws.amazon.com/greengrass/v1/developerguide/lambda-functions.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [DeleteFunctionDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/delete-function-definition.html) in *AWS CLI Command Reference*.

## delete-group

<a name="greengrass_DeleteGroup_cli_topic"></a>

The following code example shows how to use delete-group.

AWS CLI
To delete a group
The following delete-group example deletes the specified Greengrass group.

```
aws greengrass delete-group \
    --group-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Overview of the AWS IoT Greengrass group object model](https://docs.aws.amazon.com/greengrass/v1/developerguide/deployments.html#api-overview) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [DeleteGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/delete-group.html) in *AWS CLI Command Reference*.

## delete-logger-definition

<a name="greengrass_DeleteLoggerDefinition_cli_topic"></a>

The following code example shows how to use delete-logger-definition.

AWS CLI
To delete a logger definition
The following delete-logger-definition example deletes the specified logger definition, including all logger definition versions. If you delete a logger definition version that is used by a group version, the group version cannot be deployed successfully.

```
aws greengrass delete-logger-definition \
    --logger-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Monitoring with AWS IoT Greengrass logs](https://docs.aws.amazon.com/greengrass/v1/developerguide/greengrass-logs-overview.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [DeleteLoggerDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/delete-logger-definition.html) in *AWS CLI Command Reference*.

## delete-resource-definition

<a name="greengrass_DeleteResourceDefinition_cli_topic"></a>

The following code example shows how to use delete-resource-definition.

AWS CLI
To delete a resource definition
The following delete-resource-definition example deletes the specified resource definition, including all resource versions. If you delete a resource definition that is used by a group, that group can't be deployed successfully.

```
aws greengrass delete-resource-definition \
    --resource-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
This command produces no output.
For more information, see [Access local resources with Lambda functions and connectors](https://docs.aws.amazon.com/greengrass/v1/developerguide/access-local-resources.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [DeleteResourceDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/delete-resource-definition.html) in *AWS CLI Command Reference*.
