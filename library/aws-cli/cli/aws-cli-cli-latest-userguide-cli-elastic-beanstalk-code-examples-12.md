---
title: "Elastic Beanstalk examples using AWS CLI: request-environment-info"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Beanstalk examples using AWS CLI: request-environment-info."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-13.md
---

# Elastic Beanstalk examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Beanstalk examples using AWS CLI: request-environment-info.

## request-environment-info

<a name="elastic-beanstalk_RequestEnvironmentInfo_cli_topic"></a>

The following code example shows how to use request-environment-info.

AWS CLI
To request tailed logs
The following request-environment-info example requests logs from an environment named my-env.

```
aws elasticbeanstalk request-environment-info \
    --environment-name {{my-env}} \
    --info-type {{tail}}
```
This command produces no output.
After requesting logs, retrieve their location with [retrieve-environment-info](https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/retrieve-environment-info.html).
For more information, see [Viewing logs from Amazon EC2 instances in your Elastic Beanstalk environment](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.logging.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [RequestEnvironmentInfo](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/request-environment-info.html) in *AWS CLI Command Reference*.

## restart-app-server

<a name="elastic-beanstalk_RestartAppServer_cli_topic"></a>

The following code example shows how to use restart-app-server.

AWS CLI
To restart application servers
The following restart-app-server example restarts application servers on all instances in an environment named my-env.

```
aws elasticbeanstalk restart-app-server \
    --environment-name {{my-env}}
```
This command produces no output.
For more information, see [Environment actions](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environments-dashboard-actions.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [RestartAppServer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/restart-app-server.html) in *AWS CLI Command Reference*.

## retrieve-environment-info

<a name="elastic-beanstalk_RetrieveEnvironmentInfo_cli_topic"></a>

The following code example shows how to use retrieve-environment-info.

AWS CLI
To retrieve tailed logs
The following retrieve-environment-info example retrieves a link to logs from an environment named my-env.

```
aws elasticbeanstalk retrieve-environment-info \
    --environment-name {{my-env}} \
    --info-type {{tail}}
```
Output:

```
{
    "EnvironmentInfo": [
        {
            "SampleTimestamp": "2015-08-20T22:23:17.703Z",
            "Message": "https://elasticbeanstalk-us-west-2-0123456789012.s3.amazonaws.com/resources/environments/logs/tail/e-fyqyju3yjs/i-09c1c867/TailLogs-1440109397703.out?AWSAccessKeyId=AKGPT4J56IAJ2EUBL5CQ&Expires=1440195891&Signature=n%2BEalOV6A2HIOx4Rcfb7LT16bBM%3D",
            "InfoType": "tail",
            "Ec2InstanceId": "i-09c1c867"
        }
    ]
}
```
View the link in a browser. Prior to retrieval, logs must be requested with [request-environment-info](https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/request-environment-info.html).
For more information, see [Viewing logs from Amazon EC2 instances in your Elastic Beanstalk environment](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.logging.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [RetrieveEnvironmentInfo](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/retrieve-environment-info.html) in *AWS CLI Command Reference*.
