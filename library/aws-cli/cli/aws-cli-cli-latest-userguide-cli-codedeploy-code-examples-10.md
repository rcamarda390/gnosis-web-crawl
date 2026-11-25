---
title: "CodeDeploy examples using AWS CLI: get-application-revision"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: get-application-revision."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-11.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: get-application-revision.

## get-application-revision

<a name="codedeploy_GetApplicationRevision_cli_topic"></a>

The following code example shows how to use get-application-revision.

AWS CLI
To get information about an application revision
The following get-application-revision example displays information about an application revision that is associated with the specified application.

```
aws deploy get-application-revision \
    --application-name {{WordPress_App}} \
    --s3-location {{bucket=CodeDeployDemoBucket,bundleType=zip,eTag=dd56cfdEXAMPLE8e768f9d77fEXAMPLE,key=WordPressApp.zip}}
```
Output:

```
{
    "applicationName": "WordPress_App",
    "revisionInfo": {
        "description": "Application revision registered by Deployment ID: d-A1B2C3111",
        "registerTime": 1411076520.009,
        "deploymentGroups": [
            "WordPress_DG"
        ],
        "lastUsedTime": 1411076520.009,
        "firstUsedTime": 1411076520.009
    },
    "revision": {
        "revisionType": "S3",
        "s3Location": {
            "bundleType": "zip",
            "eTag": "dd56cfdEXAMPLE8e768f9d77fEXAMPLE",
            "bucket": "CodeDeployDemoBucket",
            "key": "WordPressApp.zip"
        }
    }
}
```
For more information, see [View application revision details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/application-revisions-view-details.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [GetApplicationRevision](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/get-application-revision.html) in *AWS CLI Command Reference*.

## get-application

<a name="codedeploy_GetApplication_cli_topic"></a>

The following code example shows how to use get-application.

AWS CLI
To get information about an application
The following get-application example displays information about an application that is associated with the user's AWS account.

```
aws deploy get-application \
    --application-name {{WordPress_App}}
```
Output:

```
{
    "application": {
        "applicationName": "WordPress_App",
        "applicationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "createTime": 1407878168.078,
        "linkedToGitHub": false
    }
}
```
For more information, see [View application details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/applications-view-details.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [GetApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/get-application.html) in *AWS CLI Command Reference*.

## get-deployment-config

<a name="codedeploy_GetDeploymentConfig_cli_topic"></a>

The following code example shows how to use get-deployment-config.

AWS CLI
To get information about a deployment configuration
The following get-deployment-config example displays information about a deployment configuration that is associated with the user's AWS account.

```
aws deploy get-deployment-config \
    --deployment-config-name {{ThreeQuartersHealthy}}
```
Output:

```
{
    "deploymentConfigInfo": {
        "deploymentConfigId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "minimumHealthyHosts": {
            "type": "FLEET_PERCENT",
            "value": 75
        },
        "createTime": 1411081164.379,
        "deploymentConfigName": "ThreeQuartersHealthy"
    }
}
```
For more information, see [View deployment configuration details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations-view-details.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [GetDeploymentConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/get-deployment-config.html) in *AWS CLI Command Reference*.
