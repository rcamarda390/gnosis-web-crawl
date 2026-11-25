---
title: "CloudFormation examples using AWS CLI: estimate-template-cost"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFormation examples using AWS CLI: estimate-template-cost."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-19.md
---

# CloudFormation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFormation examples using AWS CLI: estimate-template-cost.

## estimate-template-cost

<a name="cloudformation_EstimateTemplateCost_cli_topic"></a>

The following code example shows how to use estimate-template-cost.

AWS CLI
To estimate template cost
The following estimate-template-cost example generates a cost estimate for a template named template.yaml in the current folder.

```
aws cloudformation estimate-template-cost \
    --template-body {{file://template.yaml}}
```
Contents of template.yaml:

```
AWSTemplateFormatVersion: "2010-09-09"
Resources:
  MyInstance:
    Type: AWS::EC2::Instance
    Properties:
      ImageId: ami-0abcdef1234567890
      InstanceType: t3.micro
```
Output:

```
{
    "Url": "http://calculator.s3.amazonaws.com/calc5.html?key=cloudformation/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [What is AWS Pricing Calculator?](https://docs.aws.amazon.com/pricing-calculator/latest/userguide/what-is-pricing-calculator.html) in the *AWS Pricing Calculator User Guide*.
+  For API details, see [EstimateTemplateCost](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/estimate-template-cost.html) in *AWS CLI Command Reference*.

## execute-change-set

<a name="cloudformation_ExecuteChangeSet_cli_topic"></a>

The following code example shows how to use execute-change-set.

AWS CLI
To execute a change set
The following execute-change-set example executes a change set specified by change set name and stack name.

```
aws cloudformation execute-change-set \
    --change-set-name {{my-change-set}} \
    --stack-name {{my-stack}}
```
This command produces no output.
The following execute-change-set example executes a change set specified by the full ARN of the change set.

```
aws cloudformation execute-change-set \
    --change-set-name {{arn:aws:cloudformation:us-west-2:123456789012:changeSet/my-change-set/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Execute a change set for a CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets-execute.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [ExecuteChangeSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/execute-change-set.html) in *AWS CLI Command Reference*.

## execute-stack-refactor

<a name="cloudformation_ExecuteStackRefactor_cli_topic"></a>

The following code example shows how to use execute-stack-refactor.

AWS CLI
To complete a stack refactor operation
The following execute-stack-refactor example completes the stack refactor operation with the specified stack refactor ID.

```
aws cloudformation execute-stack-refactor \
    --stack-refactor-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Stack refactoring](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-refactoring.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [ExecuteStackRefactor](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/execute-stack-refactor.html) in *AWS CLI Command Reference*.
