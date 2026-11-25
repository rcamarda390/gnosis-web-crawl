---
title: "CloudFormation examples using AWS CLI: describe-stack-set-operation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFormation examples using AWS CLI: describe-stack-set-operation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-15.md
---

# CloudFormation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFormation examples using AWS CLI: describe-stack-set-operation.

## describe-stack-set-operation

<a name="cloudformation_DescribeStackSetOperation_cli_topic"></a>

The following code example shows how to use describe-stack-set-operation.

AWS CLI
To get information about a stack set operation
The following describe-stack-set-operation example displays details for an update operation on the specified stack set.

```
aws cloudformation describe-stack-set-operation \
    --stack-set-name {{enable-config}} \
    --operation-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "StackSetOperation": {
        "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "StackSetId": "enable-config:a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Action": "UPDATE",
        "Status": "SUCCEEDED",
        "OperationPreferences": {
            "RegionOrder": [
                "us-east-1",
                "us-west-2",
                "eu-west-1",
                "us-west-1"
            ],
            "FailureToleranceCount": 7,
            "MaxConcurrentCount": 2
        },
        "AdministrationRoleARN": "arn:aws:iam::123456789012:role/AWSCloudFormationStackSetAdministrationRole",
        "ExecutionRoleName": "AWSCloudFormationStackSetExecutionRole",
        "CreationTimestamp": "2019-10-03T16:28:44.377Z",
        "EndTimestamp": "2019-10-03T16:42:08.607Z"
    }
}
```
For more information, see [StackSets concepts](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [DescribeStackSetOperation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/describe-stack-set-operation.html) in *AWS CLI Command Reference*.

## describe-stack-set

<a name="cloudformation_DescribeStackSet_cli_topic"></a>

The following code example shows how to use describe-stack-set.

AWS CLI
To get information about a stack set
The following describe-stack-set example displays details about the specified stack set.

```
aws cloudformation describe-stack-set \
    --stack-set-name {{my-stack-set}}
```
Output:

```
{
    "StackSet": {
        "StackSetName": "my-stack-set",
        "StackSetId": "my-stack-set:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "Description": "Create an Amazon SNS topic",
        "Status": "ACTIVE",
        "TemplateBody": "AWSTemplateFormatVersion: '2010-09-09'\nDescription: An AWS SNS topic\nResources:\n  topic:\n    Type: AWS::SNS::Topic",
        "Parameters": [],
        "Capabilities": [],
        "Tags": [],
        "StackSetARN": "arn:aws:cloudformation:us-west-2:123456789012:stackset/enable-config:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "AdministrationRoleARN": "arn:aws:iam::123456789012:role/AWSCloudFormationStackSetAdministrationRole",
        "ExecutionRoleName": "AWSCloudFormationStackSetExecutionRole"
    }
}
```
For more information, see [Managing stacks across accounts and Regions with StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [DescribeStackSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/describe-stack-set.html) in *AWS CLI Command Reference*.
