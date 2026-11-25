---
title: "Elastic Beanstalk examples using AWS CLI: delete-environment-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Beanstalk examples using AWS CLI: delete-environment-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-6.md
---

# Elastic Beanstalk examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Beanstalk examples using AWS CLI: delete-environment-configuration.

## delete-environment-configuration

<a name="elastic-beanstalk_DeleteEnvironmentConfiguration_cli_topic"></a>

The following code example shows how to use delete-environment-configuration.

AWS CLI
To delete a draft configuration
The following delete-environment-configuration example deletes a draft configuration for an environment named my-env.

```
aws elasticbeanstalk delete-environment-configuration \
    --environment-name {{my-env}} \
    --application-name {{my-app}}
```
This command produces no output.
For more information, see [Setting configuration options after environment creation](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-configuration-methods-after.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [DeleteEnvironmentConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/delete-environment-configuration.html) in *AWS CLI Command Reference*.

## describe-application-versions

<a name="elastic-beanstalk_DescribeApplicationVersions_cli_topic"></a>

The following code example shows how to use describe-application-versions.

AWS CLI
To view information about an application version
The following describe-application-versions example retrieves information about an application version labeled v2.

```
aws elasticbeanstalk describe-application-versions \
    --application-name {{my-app}} \
    --version-labels {{"v2"}}
```
Output:

```
{
    "ApplicationVersions": [
        {
            "ApplicationName": "my-app",
            "VersionLabel": "v2",
            "Description": "update cover page",
            "DateCreated": "2015-07-23T01:32:26.079Z",
            "DateUpdated": "2015-07-23T01:32:26.079Z",
            "SourceBundle": {
                "S3Bucket": "elasticbeanstalk-us-west-2-123456789012",
                "S3Key": "my-app/5026-stage-150723_224258.war"
            }
        },
        {
            "ApplicationName": "my-app",
            "VersionLabel": "v1",
            "Description": "initial version",
            "DateCreated": "2015-07-23T22:26:10.816Z",
            "DateUpdated": "2015-07-23T22:26:10.816Z",
            "SourceBundle": {
                "S3Bucket": "elasticbeanstalk-us-west-2-123456789012",
                "S3Key": "my-app/5026-stage-150723_222618.war"
            }
        }
    ]
}
```
For more information, see [Managing application versions](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/applications-versions.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [DescribeApplicationVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/describe-application-versions.html) in *AWS CLI Command Reference*.
