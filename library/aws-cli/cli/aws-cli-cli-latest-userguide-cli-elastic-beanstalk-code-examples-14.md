---
title: "Elastic Beanstalk examples using AWS CLI: update-application"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Beanstalk examples using AWS CLI: update-application."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-15.md
---

# Elastic Beanstalk examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Beanstalk examples using AWS CLI: update-application.

## update-application

<a name="elastic-beanstalk_UpdateApplication_cli_topic"></a>

The following code example shows how to use update-application.

AWS CLI
To change an application's description
The following update-application example updates the description of an application named my-app.

```
aws elasticbeanstalk update-application \
    --application-name {{my-app}} \
    --description {{"my Elastic Beanstalk application"}}
```
Output:

```
{
    "Application": {
        "ApplicationName": "my-app",
        "Description": "my Elastic Beanstalk application",
        "Versions": [
            "2fba-stage-150819_234450",
            "bf07-stage-150820_214945",
            "93f8",
            "fd7c-stage-150820_000431",
            "22a0-stage-150819_185942"
        ],
        "DateCreated": "2015-08-13T19:15:50.449Z",
        "ConfigurationTemplates": [],
        "DateUpdated": "2015-08-20T22:34:56.195Z"
    }
}
```
For more information, see [Managing Elastic Beanstalk applications](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/applications.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [UpdateApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/update-application.html) in *AWS CLI Command Reference*.

## update-configuration-template

<a name="elastic-beanstalk_UpdateConfigurationTemplate_cli_topic"></a>

The following code example shows how to use update-configuration-template.

AWS CLI
To update a configuration template
The following update-configuration-template example removes the configured CloudWatch custom health metrics configuration ConfigDocument from a saved configuration template named my-template.

```
aws elasticbeanstalk update-configuration-template \
    --template-name {{my-template}} \
    --application-name {{my-app}} \
    --options-to-remove {{Namespace=aws:elasticbeanstalk:healthreporting:system,OptionName=ConfigDocument}}
```
Output:

```
{
    "ApplicationName": "my-app",
    "TemplateName": "my-template",
    "DateCreated": "2015-08-20T22:39:31Z",
    "DateUpdated": "2015-08-20T22:43:11Z",
    "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8"
}
```
For more information about namespaces and supported options, see [Configuration options](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/command-options.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [UpdateConfigurationTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/update-configuration-template.html) in *AWS CLI Command Reference*.
