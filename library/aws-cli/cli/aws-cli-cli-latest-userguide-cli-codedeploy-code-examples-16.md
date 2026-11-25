---
title: "CodeDeploy examples using AWS CLI: list-deployment-configs"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: list-deployment-configs."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-17.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: list-deployment-configs.

## list-deployment-configs

<a name="codedeploy_ListDeploymentConfigs_cli_topic"></a>

The following code example shows how to use list-deployment-configs.

AWS CLI
To get information about deployment configurations
The following list-deployment-configs example displays information about all deployment configurations that are associated with the user's AWS account.

```
aws deploy list-deployment-configs
```
Output:

```
{
    "deploymentConfigsList": [
        "ThreeQuartersHealthy",
        "CodeDeployDefault.AllAtOnce",
        "CodeDeployDefault.HalfAtATime",
        "CodeDeployDefault.OneAtATime"
    ]
}
```
For more information, see [View deployment configuration details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations-view-details.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [ListDeploymentConfigs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/list-deployment-configs.html) in *AWS CLI Command Reference*.

## list-deployment-groups

<a name="codedeploy_ListDeploymentGroups_cli_topic"></a>

The following code example shows how to use list-deployment-groups.

AWS CLI
To get information about deployment groups
The following list-deployment-groups example displays information about all deployment groups that are associated with the specified application.

```
aws deploy list-deployment-groups \
    --application-name {{WordPress_App}}
```
Output:

```
{
    "applicationName": "WordPress_App",
    "deploymentGroups": [
        "WordPress_DG",
        "WordPress_Beta_DG"
    ]
}
```
For more information, see [View deployment group details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-groups-view-details.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [ListDeploymentGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/list-deployment-groups.html) in *AWS CLI Command Reference*.

## list-deployment-instances

<a name="codedeploy_ListDeploymentInstances_cli_topic"></a>

The following code example shows how to use list-deployment-instances.

AWS CLI
To get information about deployment instances
The following list-deployment-instances example displays information about all deployment instances that are associated with the specified deployment.

```
aws deploy list-deployment-instances \
    --deployment-id {{d-A1B2C3111}} \
    --instance-status-filter {{Succeeded}}
```
Output:

```
{
    "instancesList": [
        "i-EXAMPLE11",
        "i-EXAMPLE22"
    ]
}
```
For more information, see [View instance details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-view-details.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [ListDeploymentInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/list-deployment-instances.html) in *AWS CLI Command Reference*.

## list-deployment-targets

<a name="codedeploy_ListDeploymentTargets_cli_topic"></a>

The following code example shows how to use list-deployment-targets.

AWS CLI
To retrieve a list of target IDs that are associated with a deployment
The following list-deployment-targets example retrieves a list of target IDs associated with deployments that have a status of "Failed" or "InProgress".

```
aws deploy list-deployment-targets \
    --deployment-id {{"d-A1B2C3111"}} \
    --target-filters "{\"TargetStatus\":[\"Failed\",\"InProgress\"]}"
```
Output:

```
{
    "targetIds": [
        "i-0f1558aaf90e5f1f9"
    ]
}
```
For more information, see [View instance details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-view-details.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [ListDeploymentTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/list-deployment-targets.html) in *AWS CLI Command Reference*.
