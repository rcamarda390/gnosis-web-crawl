---
title: "Elastic Beanstalk examples using AWS CLI: create-storage-location"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Beanstalk examples using AWS CLI: create-storage-location."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-5.md
---

# Elastic Beanstalk examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Beanstalk examples using AWS CLI: create-storage-location.

## create-storage-location

<a name="elastic-beanstalk_CreateStorageLocation_cli_topic"></a>

The following code example shows how to use create-storage-location.

AWS CLI
To create a storage location
The following create-storage-location example creates a storage location in Amazon S3.

```
aws elasticbeanstalk create-storage-location
```
Output:

```
{
    "S3Bucket": "elasticbeanstalk-us-west-2-0123456789012"
}
```
For more information, see [Using Elastic Beanstalk with Amazon S3](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.S3.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [CreateStorageLocation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/create-storage-location.html) in *AWS CLI Command Reference*.

## delete-application-version

<a name="elastic-beanstalk_DeleteApplicationVersion_cli_topic"></a>

The following code example shows how to use delete-application-version.

AWS CLI
To delete an application version
The following delete-application-version example deletes an application version named 22a0-stage-150819_182129 for an application named my-app.

```
aws elasticbeanstalk delete-application-version \
    --version-label {{22a0-stage-150819_182129}} \
    --application-name {{my-app}}
```
This command produces no output.
For more information, see [Managing application versions](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/applications-versions.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [DeleteApplicationVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/delete-application-version.html) in *AWS CLI Command Reference*.

## delete-application

<a name="elastic-beanstalk_DeleteApplication_cli_topic"></a>

The following code example shows how to use delete-application.

AWS CLI
To delete an application
The following delete-application example deletes an application named my-app.

```
aws elasticbeanstalk delete-application \
    --application-name {{my-app}}
```
This command produces no output.
For more information, see [Managing Elastic Beanstalk applications](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/applications.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [DeleteApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/delete-application.html) in *AWS CLI Command Reference*.

## delete-configuration-template

<a name="elastic-beanstalk_DeleteConfigurationTemplate_cli_topic"></a>

The following code example shows how to use delete-configuration-template.

AWS CLI
To delete a configuration template
The following delete-configuration-template example deletes a configuration template named my-template for an application named my-app.

```
aws elasticbeanstalk delete-configuration-template \
    --template-name {{my-template}} \
    --application-name {{my-app}}
```
This command produces no output.
For more information, see [Using Elastic Beanstalk saved configurations](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-configuration-savedconfig.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [DeleteConfigurationTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/delete-configuration-template.html) in *AWS CLI Command Reference*.
