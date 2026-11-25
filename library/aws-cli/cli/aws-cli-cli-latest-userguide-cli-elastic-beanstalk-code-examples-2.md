---
title: "Elastic Beanstalk examples using AWS CLI: create-application"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Beanstalk examples using AWS CLI: create-application."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-3.md
---

# Elastic Beanstalk examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Beanstalk examples using AWS CLI: create-application.

## create-application

<a name="elastic-beanstalk_CreateApplication_cli_topic"></a>

The following code example shows how to use create-application.

AWS CLI
To create a new application
The following create-application example creates a new application named "MyApp".

```
aws elasticbeanstalk create-application \
    --application-name {{MyApp}} \
    --description {{"my application"}}
```
The create-application command only configures the application's name and description. To upload source code for the application, create an initial version of the application using create-application-version. create-application-version also has an auto-create-application option that lets you create the application and the application version in one step.
Output:

```
{
    "Application": {
        "ApplicationName": "MyApp",
        "ConfigurationTemplates": [],
        "DateUpdated": "2015-02-12T18:32:21.181Z",
        "Description": "my application",
        "DateCreated": "2015-02-12T18:32:21.181Z"
    }
}
```
For more information, see [Managing Elastic Beanstalk applications](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/applications.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [CreateApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/create-application.html) in *AWS CLI Command Reference*.

## create-configuration-template

<a name="elastic-beanstalk_CreateConfigurationTemplate_cli_topic"></a>

The following code example shows how to use create-configuration-template.

AWS CLI
To create a configuration template
The following create-configuration-template example creates a configuration template named my-app-v1 from the settings applied to an environment with the id e-rpqsewtp2j.

```
aws elasticbeanstalk create-configuration-template \
    --application-name {{my-app}} \
    --template-name {{my-app-v1}} \
    --environment-id {{e-rpqsewtp2j}}
```
Output:

```
{
    "ApplicationName": "my-app",
    "TemplateName": "my-app-v1",
    "DateCreated": "2015-08-12T18:40:39Z",
    "DateUpdated": "2015-08-12T18:40:39Z",
    "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8"
}
```
For more information, see [Using Elastic Beanstalk saved configurations](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-configuration-savedconfig.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [CreateConfigurationTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/create-configuration-template.html) in *AWS CLI Command Reference*.
