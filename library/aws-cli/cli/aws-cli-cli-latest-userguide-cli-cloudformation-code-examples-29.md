---
title: "CloudFormation examples using AWS CLI: set-stack-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFormation examples using AWS CLI: set-stack-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-28.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-30.md
---

# CloudFormation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFormation examples using AWS CLI: set-stack-policy.

## set-stack-policy

<a name="cloudformation_SetStackPolicy_cli_topic"></a>

The following code example shows how to use set-stack-policy.

AWS CLI
To apply a stack policy
The following set-stack-policy example disables updates for the specified resource in the specified stack. stack-policy.json is a JSON document that defines the operations allowed on resources in the stack.

```
aws cloudformation set-stack-policy \
    --stack-name {{my-stack}} \
    --stack-policy-body {{file://stack-policy.json}}
```
Contents of stack-policy.json:

```
{
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "Update:*",
            "Principal": "*",
            "Resource": "*"
        },
        {
            "Effect": "Deny",
            "Action": "Update:*",
            "Principal": "*",
            "Resource": "LogicalResourceId/bucket"
        }
    ]
}
```
This command produces no output.
For more information, see [Prevent updates to stack resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/protect-stack-resources.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [SetStackPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/set-stack-policy.html) in *AWS CLI Command Reference*.

## set-type-configuration

<a name="cloudformation_SetTypeConfiguration_cli_topic"></a>

The following code example shows how to use set-type-configuration.

AWS CLI
To configure data
The following set-type-configuration example specifies the configuration data for a registered CloudFormation extension, in the given account and Region.

```
aws cloudformation set-type-configuration \
    --type {{RESOURCE}} \
    --type-name {{Example::Test::Type}} \
    --configuration-alias {{default}} \
    --configuration "{\"CredentialKey\": \"testUserCredential\"}"
```
Output:

```
{
    "ConfigurationArn": "arn:aws:cloudformation:us-west-2:123456789012:type-configuration/resource/Example-Test-Type/default"
}
```
For more information, see [Using the AWS CloudFormation registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [SetTypeConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/set-type-configuration.html) in *AWS CLI Command Reference*.

## set-type-default-version

<a name="cloudformation_SetTypeDefaultVersion_cli_topic"></a>

The following code example shows how to use set-type-default-version.

AWS CLI
To set a type's default version
The following set-type-default-version example sets the specified type version to be used as the default for this type.

```
aws cloudformation set-type-default-version \
    --type {{RESOURCE}} \
    --type-name {{My::Logs::LogGroup}} \
    --version-id {{00000003}}
```
This command produces no output.
For more information, see [Using the CloudFormation Registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html) in the *AWS CloudFormation Users Guide*.
+  For API details, see [SetTypeDefaultVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/set-type-default-version.html) in *AWS CLI Command Reference*.

## signal-resource

<a name="cloudformation_SignalResource_cli_topic"></a>

The following code example shows how to use signal-resource.

AWS CLI
To signal a resource
The following signal-resource example signals success to fulfill the wait condition named MyWaitCondition in the stack named my-stack.

```
aws cloudformation signal-resource \
    --stack-name {{my-stack}} \
    --logical-resource-id {{MyWaitCondition}} \
    --unique-id {{1234}} \
    --status {{SUCCESS}}
```
This command produces no output.
For more information, see [Create wait conditions in a CloudFormation template](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-waitcondition.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [SignalResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/signal-resource.html) in *AWS CLI Command Reference*.
