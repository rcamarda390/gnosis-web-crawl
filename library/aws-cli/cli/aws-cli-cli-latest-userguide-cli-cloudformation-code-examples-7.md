---
title: "CloudFormation examples using AWS CLI: deploy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFormation examples using AWS CLI: deploy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-8.md
---

# CloudFormation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFormation examples using AWS CLI: deploy.

## deploy

<a name="cloudformation_Deploy_cli_topic"></a>

The following code example shows how to use deploy.

AWS CLI
To deploy a template to a stack
The following deploy example deploys a template named template.json to a stack named my-new-stack.

```
aws cloudformation deploy \
    --template-file {{/path_to_template/template.json}} \
    --stack-name {{my-new-stack}} \
    --parameter-overrides {{Key1=Value1}} {{Key2=Value2}} \
    --tags {{Key1=Value1}} {{Key2=Value2}}
```
The following command deploys the same template using parameters from the JSON file parameters.json.

```
aws cloudformation deploy \
    --template-file {{/path_to_template/template.json}} \
    --stack-name {{my-new-stack}} \
    --parameter-overrides {{file://path_to_parameters/parameters.json}} \
    --tags {{Key1=Value1}} {{Key2=Value2}}
```
Contents of parameters.json:

```
[
    "Key1=Value1",
    "Key2=Value2"
]
```
Output:

```
Waiting for changeset to be created..
Waiting for stack create/update to complete
Successfully created/updated stack - my-new-stack
```
Supported JSON syntaxOriginal format:

```
[
    "Key1=Value1",
    "Key2=Value2"
]
```
CloudFormation like format:

```
[
    {
        "ParameterKey": "Key1",
        "ParameterValue": "Value1"
    },
    {
        "ParameterKey": "Key2",
        "ParameterValue": "Value2"
    }
]
```
Only ParameterKey and ParameterValue are expected keys, command will throw an exception if receives unexpected keys (e.g. UsePreviousValue or ResolvedValue).CodePipeline like format:

## deploy (cont. 1)

```
[
    "Parameters": {
        "Key1": "Value1",
        "Key2": "Value2"
    }
]
```
For more information, see [Examples of CloudFormation stack operation commands for the AWS CLI and PowerShell](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service_code_examples.html#deploy-sdk) in the *AWS CloudFormation User Guide*.
[Examples of CloudFormation stack operation commands for the AWS CLI and PowerShell](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service_code_examples.html#deploy-sdk) in the *AWS CloudFormation User Guide*.
 in the *AWS CloudFormation User Guide*.
*AWS CloudFormation User Guide*.
.
+  For API details, see [Deploy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/deploy.html) in *AWS CLI Command Reference*.

## deregister-type

<a name="cloudformation_DeregisterType_cli_topic"></a>

The following code example shows how to use deregister-type.

AWS CLI
To deregister a type version
The following deregister-type example removes the specified type version from active use in the CloudFormation registry, so that it can no longer be used in CloudFormation operations.

```
aws cloudformation deregister-type \
    --type {{RESOURCE}} \
    --type-name {{My::Logs::LogGroup}} \
    --version-id {{00000002}}
```
This command produces no output.
For more information, see [Using the CloudFormation Registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html) in the *AWS CloudFormation Users Guide*.
+  For API details, see [DeregisterType](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/deregister-type.html) in *AWS CLI Command Reference*.
