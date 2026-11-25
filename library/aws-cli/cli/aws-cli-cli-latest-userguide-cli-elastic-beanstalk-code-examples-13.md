---
title: "Elastic Beanstalk examples using AWS CLI: swap-environment-cnames"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Beanstalk examples using AWS CLI: swap-environment-cnames."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-beanstalk-code-examples-14.md
---

# Elastic Beanstalk examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-beanstalk_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Beanstalk examples using AWS CLI: swap-environment-cnames.

## swap-environment-cnames

<a name="elastic-beanstalk_SwapEnvironmentCnames_cli_topic"></a>

The following code example shows how to use swap-environment-cnames.

AWS CLI
To swap environment CNAMES
The following swap-environment-cnames example swaps the assigned subdomains of two environments.

```
aws elasticbeanstalk swap-environment-cnames \
    --source-environment-name {{my-env-blue}} \
    --destination-environment-name {{my-env-green}}
```
This command produces no output.
For more information, see [Blue/Green deployments with Elastic Beanstalk](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.CNAMESwap.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [SwapEnvironmentCnames](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/swap-environment-cnames.html) in *AWS CLI Command Reference*.

## terminate-environment

<a name="elastic-beanstalk_TerminateEnvironment_cli_topic"></a>

The following code example shows how to use terminate-environment.

AWS CLI
To terminate an environment
The following terminate-environment example terminates an Elastic Beanstalk environment named my-env.

```
aws elasticbeanstalk terminate-environment \
    --environment-name {{my-env}}
```
Output:

```
{
    "ApplicationName": "my-app",
    "EnvironmentName": "my-env",
    "Status": "Terminating",
    "EnvironmentId": "e-fh2eravpns",
    "EndpointURL": "awseb-e-f-AWSEBLoa-1I9XUMP4-8492WNUP202574.us-west-2.elb.amazonaws.com",
    "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8",
    "CNAME": "my-env.elasticbeanstalk.com",
    "Health": "Grey",
    "AbortableOperationInProgress": false,
    "Tier": {
        "Version": " ",
        "Type": "Standard",
        "Name": "WebServer"
    },
    "DateUpdated": "2015-08-12T19:05:54.744Z",
    "DateCreated": "2015-08-12T18:52:53.622Z"
}
```
For more information, see [Terminate an Elastic Beanstalk environment](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/using-features.terminating.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [TerminateEnvironment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/terminate-environment.html) in *AWS CLI Command Reference*.

## update-application-version

<a name="elastic-beanstalk_UpdateApplicationVersion_cli_topic"></a>

The following code example shows how to use update-application-version.

AWS CLI
To change an application version's description
The following update-application-version example updates the description of an application version named 22a0-stage-150819_185942.

```
aws elasticbeanstalk update-application-version \
    --version-label {{22a0-stage-150819_185942}} \
    --application-name {{my-app}} \
    --description {{"new description"}}
```
Output:

```
{
    "ApplicationVersion": {
        "ApplicationName": "my-app",
        "VersionLabel": "22a0-stage-150819_185942",
        "Description": "new description",
        "DateCreated": "2015-08-19T18:59:17.646Z",
        "DateUpdated": "2015-08-20T22:53:28.871Z",
        "SourceBundle": {
            "S3Bucket": "elasticbeanstalk-us-west-2-0123456789012",
            "S3Key": "my-app/22a0-stage-150819_185942.war"
        }
    }
}
```
For more information, see [Managing application versions](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/applications-versions.html) in the *AWS Elastic Beanstalk Developer Guide*.
+  For API details, see [UpdateApplicationVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticbeanstalk/update-application-version.html) in *AWS CLI Command Reference*.
