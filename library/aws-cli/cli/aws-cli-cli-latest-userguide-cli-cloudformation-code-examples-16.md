---
title: "CloudFormation examples using AWS CLI: describe-type"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFormation examples using AWS CLI: describe-type."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-17.md
---

# CloudFormation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFormation examples using AWS CLI: describe-type.

## describe-type

<a name="cloudformation_DescribeType_cli_topic"></a>

The following code example shows how to use describe-type.

AWS CLI
To display type information
The following describe-type example displays information for the specified type.

```
aws cloudformation describe-type \
    --type-name {{My::Logs::LogGroup}} \
    --type {{RESOURCE}}
```
Output:

```
{
    "SourceUrl": "https://github.com/aws-cloudformation/aws-cloudformation-resource-providers-logs.git",
    "Description": "Customized resource derived from AWS::Logs::LogGroup",
    "TimeCreated": "2019-12-03T23:29:33.321Z",
    "Visibility": "PRIVATE",
    "TypeName": "My::Logs::LogGroup",
    "LastUpdated": "2019-12-03T23:29:33.321Z",
    "DeprecatedStatus": "LIVE",
    "ProvisioningType": "FULLY_MUTABLE",
    "Type": "RESOURCE",
    "Arn": "arn:aws:cloudformation:us-west-2:123456789012:type/resource/My-Logs-LogGroup/00000001",
    "Schema": "[details omitted]"
}
```
For more information, see [Using the CloudFormation Registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html) in the *AWS CloudFormation Users Guide*.
+  For API details, see [DescribeType](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/describe-type.html) in *AWS CLI Command Reference*.

## detect-stack-drift

<a name="cloudformation_DetectStackDrift_cli_topic"></a>

The following code example shows how to use detect-stack-drift.

AWS CLI
To detect drifted resources
The following detect-stack-drift example initiates drift detection for the specified stack.

```
aws cloudformation detect-stack-drift \
    --stack-name {{my-stack}}
```
Output:

```
{
    "StackDriftDetectionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
You can then use this ID with the describe-stack-resource-drifts command to describe drifted resources.
For more information, see [Detect drift on an entire CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/detect-drift-stack.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [DetectStackDrift](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/detect-stack-drift.html) in *AWS CLI Command Reference*.

## detect-stack-resource-drift

<a name="cloudformation_DetectStackResourceDrift_cli_topic"></a>

The following code example shows how to use detect-stack-resource-drift.

AWS CLI
To detect drift for a resource
The following detect-stack-resource-drift example checks a resource named MyFunction in a stack named MyStack for drift.

```
aws cloudformation detect-stack-resource-drift \
    --stack-name {{MyStack}} \
    --logical-resource-id {{MyFunction}}
```
The output shows an AWS Lambda function that was modified out-of-band.
Output:
