---
title: "AWS FIS examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_fis_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS FIS examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-fis-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-fis-code-examples-6.md
---

# AWS FIS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_fis_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS FIS examples using AWS CLI: tag-resource.

## tag-resource

<a name="fis_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a resource
The following tag-resource example tags the specified resource.

```
aws fis tag-resource \
    --resource-arn {{arn:aws:fis:us-west-2:123456789012:experiment/ABC12DeFGhI3jKLMNOP}} \
    --tags {{key1=value1,key2=value2}}
```
This command produces no output.
For more information, see [Tag your AWS FIS resources](https://docs.aws.amazon.com/fis/latest/userguide/tagging.html) in the *AWS Fault Injection Simulator User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/fis/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="fis_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To untag a resource
The following untag-resource example removes the tags from the specified resource.

```
aws fis untag-resource \
    --resource-arn {{arn:aws:fis:us-west-2:123456789012:experiment/ABC12DeFGhI3jKLMNOP}}
```
This command produces no output.
For more information, see [Tag your AWS FIS resources](https://docs.aws.amazon.com/fis/latest/userguide/tagging.html) in the *AWS Fault Injection Simulator User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/fis/untag-resource.html) in *AWS CLI Command Reference*.

## update-experiment-template

<a name="fis_UpdateExperimentTemplate_cli_topic"></a>

The following code example shows how to use update-experiment-template.

AWS CLI
To update an experiment template
The following update-experiment-template example updates the description of the specified experiment template.

```
aws fis update-experiment-template \
    --id {{ABCDE1fgHIJkLmNop}} \
    --description {{myExperimentTemplate}}
```
Output:

```
{
    "experimentTemplate": {
        "id": "ABCDE1fgHIJkLmNop",
        "description": "myExperimentTemplate",
        "targets": {
            "Instances-Target-1": {
                "resourceType": "aws:ec2:instance",
                "resourceArns": [
                    "arn:aws:ec2:us-west-2:123456789012:instance/i-12a3b4c56d78e9012"
                ],
                "selectionMode": "ALL"
            }
        },
        "actions": {
            "testaction": {
                "actionId": "aws:ec2:stop-instances",
                "parameters": {},
                "targets": {
                    "Instances": "Instances-Target-1"
                }
            }
        },
        "stopConditions": [
            {
                "source": "none"
            }
        ],
        "creationTime": 1616017191.124,
        "lastUpdateTime": 1616017859.607,
        "roleArn": "arn:aws:iam::123456789012:role/FISRole",
        "tags": {
            "key": "value"
        }
    }
}
```
For more information, see [Update an experiment template](https://docs.aws.amazon.com/fis/latest/userguide/update-template.html) in the *AWS Fault Injection Simulator User Guide*.
+  For API details, see [UpdateExperimentTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/fis/update-experiment-template.html) in *AWS CLI Command Reference*.
