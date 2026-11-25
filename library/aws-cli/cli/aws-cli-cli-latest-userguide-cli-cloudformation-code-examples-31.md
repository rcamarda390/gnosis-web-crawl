---
title: "CloudFormation examples using AWS CLI: update-stack-set"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFormation examples using AWS CLI: update-stack-set."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-30.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-32.md
---

# CloudFormation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFormation examples using AWS CLI: update-stack-set.

## update-stack-set

<a name="cloudformation_UpdateStackSet_cli_topic"></a>

The following code example shows how to use update-stack-set.

AWS CLI
To update a stack set
The following update-stack-set example adds a tag with the key name Owner and a value of IT to the stack instances in the specified stack set.

```
aws cloudformation update-stack-set \
    --stack-set-name {{my-stack-set}} \
    --use-previous-template \
    --tags {{Key=Owner,Value=IT}}
```
Output:

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Update CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-update.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [UpdateStackSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/update-stack-set.html) in *AWS CLI Command Reference*.

## update-stack

<a name="cloudformation_UpdateStack_cli_topic"></a>

The following code example shows how to use update-stack.

AWS CLI
To update AWS CloudFormation stacks
The following update-stack example updates the template and input parameters for the mystack stack.

```
aws cloudformation update-stack \
    --stack-name {{mystack}} \
    --template-url {{https://s3.amazonaws.com/sample/updated.template}} \
    --parameters {{ParameterKey=KeyPairName,ParameterValue=SampleKeyPair}} ParameterKey=SubnetIDs,ParameterValue=SampleSubnetID1\\,SampleSubnetID2
```
Output:

```
{
    "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/mystack/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
The following update-stack example updates just the SubnetIDs parameter value for the mystack stack. If you don't specify a parameter value, the default value that is specified in the template is used.

```
aws cloudformation update-stack \
    --stack-name {{mystack}} \
    --template-url {{https://s3.amazonaws.com/sample/updated.template}} \
    --parameters {{ParameterKey=KeyPairName,UsePreviousValue=true}} ParameterKey=SubnetIDs,ParameterValue=SampleSubnetID1\\,UpdatedSampleSubnetID2
```
Output:

```
{
    "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/mystack/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
The following update-stack example adds two stack notification topics to the mystack stack.

```
aws cloudformation update-stack \
    --stack-name {{mystack}} \
    --use-previous-template \
    --notification-arns {{"arn:aws:sns:use-east-1:123456789012:mytopic1"}} {{"arn:aws:sns:us-west-2:123456789012:mytopic2"}}
```
Output:

## update-stack (cont. 1)

```
{
    "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/mystack/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [AWS CloudFormation stack updates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [UpdateStack](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/update-stack.html) in *AWS CLI Command Reference*.

## update-termination-protection

<a name="cloudformation_UpdateTerminationProtection_cli_topic"></a>

The following code example shows how to use update-termination-protection.

AWS CLI
To enable termination protection
The following update-termination-protection example enables termination protection on the specified stack.

```
aws cloudformation update-termination-protection \
    --stack-name {{my-stack}} \
    --enable-termination-protection
```
Output:

```
{
    "StackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/my-stack/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Protect CloudFormation stacks from being deleted](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-protect-stacks.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [UpdateTerminationProtection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/update-termination-protection.html) in *AWS CLI Command Reference*.
