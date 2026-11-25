---
title: "Elastic Beanstalk examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Beanstalk examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-2.md
---

# Elastic Beanstalk examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Beanstalk examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Elastic Beanstalk.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## abort-environment-update

<a name="elastic-beanstalk_AbortEnvironmentUpdate_cli_topic"></a>

The following code example shows how to use abort-environment-update.

AWS CLI
To abort a deployment
The following abort-environment-update example aborts a running application version deployment for an environment named my-env.

```
aws elasticbeanstalk abort-environment-update \
    --environment-name {{my-env}}
```
This command produces no output.
For more information, see [Deploying applications to Elastic Beanstalk environments](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.deploy-existing-version.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [AbortEnvironmentUpdate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/abort-environment-update.html) in *AWS CLI Command Reference*.

## check-dns-availability

<a name="elastic-beanstalk_CheckDnsAvailability_cli_topic"></a>

The following code example shows how to use check-dns-availability.

AWS CLI
To check the availability of a CNAME
The following check-dns-availability example checks the availability of the subdomain my-cname.elasticbeanstalk.com.

```
aws elasticbeanstalk check-dns-availability \
    --cname-prefix {{my-cname}}
```
Output:

```
{
    "Available": true,
    "FullyQualifiedCNAME": "my-cname.elasticbeanstalk.com"
}
```
For more information, see [Your Elastic Beanstalk environment's Domain name](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/customdomains.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [CheckDnsAvailability](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/check-dns-availability.html) in *AWS CLI Command Reference*.

## create-application-version

<a name="elastic-beanstalk_CreateApplicationVersion_cli_topic"></a>

The following code example shows how to use create-application-version.

AWS CLI
To create a new application version
The following create-application-version example creates a new version, "v1" of an application named "MyApp".

```
aws elasticbeanstalk create-application-version \
    --application-name {{MyApp}} \
    --version-label {{v1}} \
    --description {{MyAppv1}} \
    --source-bundle S3Bucket="amzn-s3-demo-bucket",S3Key="sample.war" \
    --auto-create-application
```
The application will be created automatically if it does not already exist, due to the auto-create-application option. The source bundle is a .war file stored in an s3 bucket named "amzn-s3-demo-bucket" that contains the Apache Tomcat sample application.
Output:

```
{
    "ApplicationVersion": {
        "ApplicationName": "MyApp",
        "VersionLabel": "v1",
        "Description": "MyAppv1",
        "DateCreated": "2015-02-03T23:01:25.412Z",
        "DateUpdated": "2015-02-03T23:01:25.412Z",
        "SourceBundle": {
            "S3Bucket": "amzn-s3-demo-bucket",
            "S3Key": "sample.war"
        }
    }
}
```
For more information, see [Managing application versions](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/applications-versions.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [CreateApplicationVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/create-application-version.html) in *AWS CLI Command Reference*.
