---
title: "CodeDeploy examples using AWS CLI: create-deployment-config"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: create-deployment-config."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-8.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: create-deployment-config.

## create-deployment-config

<a name="codedeploy_CreateDeploymentConfig_cli_topic"></a>

The following code example shows how to use create-deployment-config.

AWS CLI
To create a custom deployment configuration
The following create-deployment-config example creates a custom deployment configuration and associates it with the user's AWS account.

```
aws deploy create-deployment-config \
    --deployment-config-name {{ThreeQuartersHealthy}} \
    --minimum-healthy-hosts {{type=FLEET_PERCENT,value=75}}
```
Output:

```
{
    "deploymentConfigId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Create a deployment configuration with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations-create.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [CreateDeploymentConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/create-deployment-config.html) in *AWS CLI Command Reference*.

## create-deployment-group

<a name="codedeploy_CreateDeploymentGroup_cli_topic"></a>

The following code example shows how to use create-deployment-group.

AWS CLI
To create a deployment group
The following create-deployment-group example creates a deployment group and associates it with the specified application and the user's AWS account.

```
aws deploy create-deployment-group \
    --application-name {{WordPress_App}} \
    --auto-scaling-groups {{CodeDeployDemo-ASG}} \
    --deployment-config-name {{CodeDeployDefault.OneAtATime}} \
    --deployment-group-name {{WordPress_DG}} \
    --ec2-tag-filters {{Key=Name,Value=CodeDeployDemo,Type=KEY_AND_VALUE}} \
    --service-role-arn {{arn:aws:iam::123456789012:role/CodeDeployDemoRole}}
```
Output:

```
{
    "deploymentGroupId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Create a deployment group with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-groups-create.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [CreateDeploymentGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/create-deployment-group.html) in *AWS CLI Command Reference*.

## create-deployment

<a name="codedeploy_CreateDeployment_cli_topic"></a>

The following code example shows how to use create-deployment.

AWS CLI
Example 1: To create a CodeDeploy deployment using the EC2/On-premises compute platform
The following create-deployment example creates a deployment and associates it with the user's AWS account.

```
aws deploy create-deployment \
    --application-name {{WordPress_App}} \
    --deployment-config-name {{CodeDeployDefault.OneAtATime}} \
    --deployment-group-name {{WordPress_DG}} \
    --description {{"My demo deployment"}} \
    --s3-location {{bucket=CodeDeployDemoBucket,bundleType=zip,eTag=dd56cfdEXAMPLE8e768f9d77fEXAMPLE,key=WordPressApp.zip}}
```
Output:

```
{
    "deploymentId": "d-A1B2C3111"
}
```
For more information, see [Create an EC2/On-Premises Compute Platform deployment (CLI)](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployments-create-cli.html) in the *AWS CodeDeploy User Guide*.
Example 2: To create a CodeDeploy deployment using the Amazon ECS compute platform
The following create-deployment example deploys an Amazon ECS service by using the settings in the file create-deployment.json.

```
aws deploy create-deployment \
    --cli-input-json {{file://create-deployment.json}}
```
Contents of create-deployment.json:

```
{
    "applicationName": "ecs-deployment",
    "deploymentGroupName": "ecs-deployment-dg",
    "revision": {
        "revisionType": "S3",
        "s3Location": {
            "bucket": "ecs-deployment-bucket",
            "key": "appspec.yaml",
            "bundleType": "YAML"
        }
    }
}
```
That file, in turn, retrieves the following file appspec.yaml from an S3 bucket called ecs-deployment-bucket.
