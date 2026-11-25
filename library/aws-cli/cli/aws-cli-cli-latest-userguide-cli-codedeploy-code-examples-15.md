---
title: "CodeDeploy examples using AWS CLI: install"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: install."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-16.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: install.

## install

<a name="codedeploy_Install_cli_topic"></a>

The following code example shows how to use install.

AWS CLI
To install an on-premises instance
The following install example copies the on-premises configuration file from the specified location on the instance to the location on the instance that the AWS CodeDeploy Agent expects to find it. It also installs the AWS CodeDeploy Agent on the instance. It does not create any IAM user, nor register the on-premises instance with AWS CodeDeploy, nor associate any on-premises instance tags in AWS CodeDeploy for the instance.

```
aws deploy install \
    --override-config \
    --config-file C:\temp\codedeploy.onpremises.yml \
    --agent-installer {{s3://aws-codedeploy-us-west-2/latest/codedeploy-agent.msi}}
```
Output:

```
Creating the on-premises instance configuration file... DONE
Installing the AWS CodeDeploy Agent... DONE
```
For more information, see [Use the register command (IAM user ARN) to register an on-premises instance](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-on-premises-register-instance.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [Install](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/install.html) in *AWS CLI Command Reference*.

## list-application-revisions

<a name="codedeploy_ListApplicationRevisions_cli_topic"></a>

The following code example shows how to use list-application-revisions.

AWS CLI
To get information about application revisions
The following list-application-revisions example displays information about all application revisions that are associated with the specified application.

```
aws deploy list-application-revisions \
    --application-name {{WordPress_App}} \
    --s3-bucket {{CodeDeployDemoBucket}} \
    --deployed {{exclude}} \
    --s3-key-prefix {{WordPress_}} \
    --sort-by {{lastUsedTime}} \
    --sort-order {{descending}}
```
Output:

```
{
    "revisions": [
        {
            "revisionType": "S3",
            "s3Location": {
                "version": "uTecLusvCB_JqHFXtfUcyfV8bEXAMPLE",
                "bucket": "CodeDeployDemoBucket",
                "key": "WordPress_App.zip",
                "bundleType": "zip"
            }
        },
        {
            "revisionType": "S3",
            "s3Location": {
                "version": "tMk.UxgDpMEVb7V187ZM6wVAWEXAMPLE",
                "bucket": "CodeDeployDemoBucket",
                "key": "WordPress_App_2-0.zip",
                "bundleType": "zip"
            }
        }
    ]
}
```
For more information, see [View application revision details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/application-revisions-view-details.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [ListApplicationRevisions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/list-application-revisions.html) in *AWS CLI Command Reference*.

## list-applications

<a name="codedeploy_ListApplications_cli_topic"></a>

The following code example shows how to use list-applications.

AWS CLI
To get information about applications
The following list-applications example displays information about all applications that are associated with the user's AWS account.

```
aws deploy list-applications
```
Output:

```
{
    "applications": [
        "WordPress_App",
        "MyOther_App"
    ]
}
```
For more information, see [View application details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/applications-view-details.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [ListApplications](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/list-applications.html) in *AWS CLI Command Reference*.
