---
title: "CodeDeploy examples using AWS CLI: get-deployment-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: get-deployment-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-12.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: get-deployment-group.

## get-deployment-group

<a name="codedeploy_GetDeploymentGroup_cli_topic"></a>

The following code example shows how to use get-deployment-group.

AWS CLI
To view information about a deployment group
The following get-deployment-group example displays information about a deployment group that is associated with the specified application.

```
aws deploy get-deployment-group \
    --application-name {{WordPress_App}} \
    --deployment-group-name {{WordPress_DG}}
```
Output:

```
{
    "deploymentGroupInfo": {
        "applicationName": "WordPress_App",
        "autoScalingGroups": [
            {
                "name": "CodeDeployDemo-ASG"
            }
        ],
        "deploymentConfigName": "CodeDeployDefault.OneAtATime",
        "ec2TagFilters": [
            {
                "Type": "KEY_AND_VALUE",
                "Value": "CodeDeployDemo",
                "Key": "Name"
            }
        ],
        "deploymentGroupId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "serviceRoleArn": "arn:aws:iam::123456789012:role/CodeDeployDemoRole",
        "deploymentGroupName": "WordPress_DG"
    }
}
```
For more information, see [View deployment group details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-groups-view-details.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [GetDeploymentGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/get-deployment-group.html) in *AWS CLI Command Reference*.

## get-deployment-instance

<a name="codedeploy_GetDeploymentInstance_cli_topic"></a>

The following code example shows how to use get-deployment-instance.

AWS CLI
To get information about a deployment instance
The following get-deployment-instance example displays information about a deployment instance that is associated with the specified deployment.

```
aws deploy get-deployment-instance \
    --deployment-id {{d-QA4G4F9EX}} \
    --instance-id {{i-902e9fEX}}
```
Output:

## get-deployment-instance (cont. 1)

```
{
    "instanceSummary": {
        "instanceId": "arn:aws:ec2:us-west-2:80398EXAMPLE:instance/i-902e9fEX",
        "lifecycleEvents": [
            {
                "status": "Succeeded",
                "endTime": 1408480726.569,
                "startTime": 1408480726.437,
                "lifecycleEventName": "ApplicationStop"
            },
            {
                "status": "Succeeded",
                "endTime": 1408480728.016,
                "startTime": 1408480727.665,
                "lifecycleEventName": "DownloadBundle"
            },
            {
                "status": "Succeeded",
                "endTime": 1408480729.744,
                "startTime": 1408480729.125,
                "lifecycleEventName": "BeforeInstall"
            },
            {
                "status": "Succeeded",
                "endTime": 1408480730.979,
                "startTime": 1408480730.844,
                "lifecycleEventName": "Install"
            },
            {
                "status": "Failed",
                "endTime": 1408480732.603,
                "startTime": 1408480732.1,
                "lifecycleEventName": "AfterInstall"
            },
            {
                "status": "Skipped",
                "endTime": 1408480732.606,
                "lifecycleEventName": "ApplicationStart"
            },
            {
                "status": "Skipped",
                "endTime": 1408480732.606,
                "lifecycleEventName": "ValidateService"
            }
        ],
        "deploymentId": "d-QA4G4F9EX",
        "lastUpdatedAt": 1408480733.152,
        "status": "Failed"
    }
}
```
For more information, see [View instance details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-view-details.html) in the *AWS CodeDeploy User Guide*.

## get-deployment-instance (cont. 2)

+  For API details, see [GetDeploymentInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/get-deployment-instance.html) in *AWS CLI Command Reference*.
