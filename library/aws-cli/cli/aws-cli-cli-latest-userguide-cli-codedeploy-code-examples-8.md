---
title: "CodeDeploy examples using AWS CLI: create-deployment (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: create-deployment (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-9.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: create-deployment (cont. 1).

## create-deployment (cont. 1)

```
version: 0.0
Resources:
  - TargetService:
      Type: AWS::ECS::Service
      Properties:
        TaskDefinition: "arn:aws:ecs:region:123456789012:task-definition/ecs-task-def:2"
        LoadBalancerInfo:
          ContainerName: "sample-app"
          ContainerPort: 80
        PlatformVersion: "LATEST"
```
Output:

```
{
    "deploymentId": "d-1234ABCDE"
}
```
For more information, see [Create an Amazon ECS Compute Platform deployment (CLI)](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployments-create-ecs-cli.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [CreateDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/create-deployment.html) in *AWS CLI Command Reference*.

## delete-application

<a name="codedeploy_DeleteApplication_cli_topic"></a>

The following code example shows how to use delete-application.

AWS CLI
To delete an application
The following delete-application example deletes the specified application that is associated with the user's AWS account.

```
aws deploy delete-application \
    --application-name {{WordPress_App}}
```
This command produces no output.
For more information, see [Delete an application in CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/applications-delete.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [DeleteApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/delete-application.html) in *AWS CLI Command Reference*.

## delete-deployment-config

<a name="codedeploy_DeleteDeploymentConfig_cli_topic"></a>

The following code example shows how to use delete-deployment-config.

AWS CLI
To delete a deployment configuration
The following delete-deployment-config example deletes a custom deployment configuration that is associated with the user's AWS account.

```
aws deploy delete-deployment-config \
    --deployment-config-name {{ThreeQuartersHealthy}}
```
This command produces no output.
For more information, see [Delete a deployment configuration with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations-delete.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [DeleteDeploymentConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/delete-deployment-config.html) in *AWS CLI Command Reference*.

## delete-deployment-group

<a name="codedeploy_DeleteDeploymentGroup_cli_topic"></a>

The following code example shows how to use delete-deployment-group.

AWS CLI
To delete a deployment group
The following delete-deployment-group example deletes a deployment group that is associated with the specified application.

```
aws deploy delete-deployment-group \
    --application-name {{WordPress_App}} \
    --deployment-group-name {{WordPress_DG}}
```
Output:

```
{
    "hooksNotCleanedUp": []
}
```
For more information, see [Delete a deployment group with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-groups-delete.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [DeleteDeploymentGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/delete-deployment-group.html) in *AWS CLI Command Reference*.

## delete-git-hub-account-token

<a name="codedeploy_DeleteGitHubAccountToken_cli_topic"></a>

The following code example shows how to use delete-git-hub-account-token.

AWS CLI
To deletes a GitHub account connection
The following delete-git-hub-account-token example deletes the connection of the specified GitHub account.

```
aws deploy delete-git-hub-account-token \
    --token-name {{my-github-account}}
```
Output:

```
{
    "tokenName": "my-github-account"
}
```
For more information, see [Integrating CodeDeploy with GitHub](https://docs.aws.amazon.com/codedeploy/latest/userguide/integrations-partners-github.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [DeleteGitHubAccountToken](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/delete-git-hub-account-token.html) in *AWS CLI Command Reference*.
