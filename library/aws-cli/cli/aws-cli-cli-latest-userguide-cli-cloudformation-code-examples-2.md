---
title: "CloudFormation examples using AWS CLI: continue-update-rollback"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFormation examples using AWS CLI: continue-update-rollback."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-3.md
---

# CloudFormation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFormation examples using AWS CLI: continue-update-rollback.

## continue-update-rollback

<a name="cloudformation_ContinueUpdateRollback_cli_topic"></a>

The following code example shows how to use continue-update-rollback.

AWS CLI
To retry an update rollback
The following continue-update-rollback example resumes a rollback operation from a previously failed stack update.

```
aws cloudformation continue-update-rollback \
    --stack-name {{my-stack}}
```
This command produces no output.
For more information, see [Continue rolling back an update](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-continueupdaterollback.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [ContinueUpdateRollback](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/continue-update-rollback.html) in *AWS CLI Command Reference*.

## create-change-set

<a name="cloudformation_CreateChangeSet_cli_topic"></a>

The following code example shows how to use create-change-set.

AWS CLI
To create a change set
The following create-change-set example creates a change set with the CAPABILITY_IAM capability. The file template.yaml is an AWS CloudFormation template in the current folder that defines a stack that includes IAM resources.

```
aws cloudformation create-change-set \
    --stack-name {{my-application}} \
    --change-set-name {{my-change-set}} \
    --template-body {{file://template.yaml}} \
    --capabilities {{CAPABILITY_IAM}}
```
Contents of template.yaml:

```
AWSTemplateFormatVersion: '2010-09-09'
Description: Stack that includes an IAM role
Resources:
  MyRole:
    Type: AWS::IAM::Role
    Properties:
      AssumeRolePolicyDocument:
        Version: '2012-10-17'
        Statement:
          - Effect: Allow
            Principal:
              Service: lambda.amazonaws.com
            Action: sts:AssumeRole
      ManagedPolicyArns:
        - arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole
```
Output:

```
{
    "Id": "arn:aws:cloudformation:us-west-2:123456789012:changeSet/my-change-set/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/my-application/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Create a change set for a CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets-create.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [CreateChangeSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/create-change-set.html) in *AWS CLI Command Reference*.
