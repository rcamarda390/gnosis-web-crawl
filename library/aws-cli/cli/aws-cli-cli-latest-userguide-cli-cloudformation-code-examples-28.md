---
title: "CloudFormation examples using AWS CLI: package"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFormation examples using AWS CLI: package."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-27.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudformation-code-examples-29.md
---

# CloudFormation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFormation examples using AWS CLI: package.

## package

<a name="cloudformation_Package_cli_topic"></a>

The following code example shows how to use package.

AWS CLI
To package local artifacts and export a template
The following package example exports a template named template.json by uploading local artifacts to the S3 bucket bucket-name and writes the exported template to packaged-template.json.

```
aws cloudformation package \
    --template-file {{/path_to_template/template.json}} \
    --s3-bucket {{bucket-name}} \
    --output-template-file {{packaged-template.json}} \
    --use-json
```
Output:

```
Successfully packaged artifacts and wrote output template to file packaged-template.json.
Execute the following command to deploy the packaged template
aws cloudformation deploy --template-file /path_to_current_directory/packaged-template.json --stack-name <YOUR STACK NAME>
```
For more information, see [Upload local artifacts to an S3 bucket with the AWS CLI](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-cli-package.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [Package](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/package.html) in *AWS CLI Command Reference*.

## publish-type

<a name="cloudformation_PublishType_cli_topic"></a>

The following code example shows how to use publish-type.

AWS CLI
To publish an extension
The following publish-type example publishes the specified extension to the CloudFormation registry as a public extension in this Region.

```
aws cloudformation publish-type \
    --type {{RESOURCE}} \
    --type-name {{Example::Test::1234567890abcdef0}}
```
Output:

```
{
    "PublicTypeArn":"arn:aws:cloudformation:us-west-2::type/resource/000q6TfUovXsEMmgKowxDZLlwqr2QUshd2e75c8c/Example-Test-1234567890abcdef0/1.0.0"
}
```
For more information, see [Using the AWS CloudFormation registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [PublishType](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/publish-type.html) in *AWS CLI Command Reference*.

## register-publisher

<a name="cloudformation_RegisterPublisher_cli_topic"></a>

The following code example shows how to use register-publisher.

AWS CLI
To register a publisher
The following register-publisher example registers a publisher and accepts the terms and condition parameter.

```
aws cloudformation register-publisher \
    --accept-terms-and-conditions
```
Output:

```
{
    "PublisherId": "000q6TfUovXsEMmgKowxDZLlwqr2QUshd2e75c8c"
}
```
For more information, see [Using the AWS CloudFormation registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html) in the *AWS CloudFormation User Guide*.
+  For API details, see [RegisterPublisher](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/register-publisher.html) in *AWS CLI Command Reference*.

## register-type

<a name="cloudformation_RegisterType_cli_topic"></a>

The following code example shows how to use register-type.

AWS CLI
To register a resource type
The following register-type example registers the specified resource type as a private resource type in the user's account.

```
aws cloudformation register-type \
    --type-name {{My::Organization::ResourceName}} \
    --schema-handler-package {{s3://amzn-s3-demo-bucket_name/my-organization-resource_name.zip}} \
    --type {{RESOURCE}}
```
Output:

```
{
    "RegistrationToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Registering extensions for use in the CloudFormation registry](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-register.html) in the *CloudFormation Command Line Interface (CLI) User Guide*.
+  For API details, see [RegisterType](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudformation/register-type.html) in *AWS CLI Command Reference*.
