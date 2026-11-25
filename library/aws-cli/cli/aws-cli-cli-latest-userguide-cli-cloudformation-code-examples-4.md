---
title: "CloudFormation examples using AWS CLI: create-stack-refactor"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFormation examples using AWS CLI: create-stack-refactor."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-5.md
---

# CloudFormation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFormation examples using AWS CLI: create-stack-refactor.

## create-stack-refactor

<a name="cloudformation_CreateStackRefactor_cli_topic"></a>

The following code example shows how to use create-stack-refactor.

AWS CLI
To create the stack definition for a stack refactor operation
The following create-stack-refactor example creates the stack definition for stack refactoring.

```
aws cloudformation create-stack-refactor \
    --stack-definitions {{StackName=Stack1,TemplateBody@=file://template1-updated.yaml}} {{StackName=Stack2,TemplateBody@=file://template2-updated.yaml}}
```
Contents of template1-updated.yaml:

```
AWSTemplateFormatVersion: "2010-09-09"
Resources:
  MyBucket:
    Type: AWS::S3::Bucket
```
Contents of template2-updated.yaml:

```
AWSTemplateFormatVersion: "2010-09-09"
Resources:
  MyQueue:
    Type: AWS::SQS::Queue
  MyTopic:
    Type: AWS::SNS::Topic
```
Output:

```
{
    "StackRefactorId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Stack refactoring](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-refactoring.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [CreateStackRefactor](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/create-stack-refactor.html) in *AWS CLI Command Reference*.

## create-stack-set

<a name="cloudformation_CreateStackSet_cli_topic"></a>

The following code example shows how to use create-stack-set.

AWS CLI
To create a stack set
The following create-stack-set example creates a stack set using the specified YAML file temlplate. template.yaml is an AWS CloudFormation template in the current folder that defines a stack.

```
aws cloudformation create-stack-set \
    --stack-set-name {{my-stack-set}} \
    --template-body {{file://template.yaml}} \
    --description {{"SNS topic"}}
```
Contents of template.yaml:

```
AWSTemplateFormatVersion: "2010-09-09"
Description: SNS topic
Resources:
  MyTopic:
    Type: AWS::SNS::Topic
```
Output:

```
{
    "StackSetId": "my-stack-set:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
To add stack instances to the stack set, use the create-stack-instances command.
For more information, see [Create CloudFormation StackSets with self-managed permissions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-getting-started-create-self-managed.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [CreateStackSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/create-stack-set.html) in *AWS CLI Command Reference*.
