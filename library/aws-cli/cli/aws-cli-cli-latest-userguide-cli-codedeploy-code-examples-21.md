---
title: "CodeDeploy examples using AWS CLI: update-application"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: update-application."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-20.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: update-application.

## update-application

<a name="codedeploy_UpdateApplication_cli_topic"></a>

The following code example shows how to use update-application.

AWS CLI
To change details of an application
The following update-application example changes the name of an application that is associated with the user's AWS account.

```
aws deploy update-application \
    --application-name {{WordPress_App}} \
    --new-application-name {{My_WordPress_App}}
```
This command produces no output.
For more information, see [Rename a CodeDeploy application](https://docs.aws.amazon.com/codedeploy/latest/userguide/applications-rename.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [UpdateApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/update-application.html) in *AWS CLI Command Reference*.

## update-deployment-group

<a name="codedeploy_UpdateDeploymentGroup_cli_topic"></a>

The following code example shows how to use update-deployment-group.

AWS CLI
To change information about a deployment group
The following update-deployment-group example changes the settings of a deployment group that is associated with the specified application.

```
aws deploy update-deployment-group \
    --application-name {{WordPress_App}} \
    --auto-scaling-groups {{My_CodeDeployDemo_ASG}} \
    --current-deployment-group-name {{WordPress_DG}} \
    --deployment-config-name {{CodeDeployDefault.AllAtOnce}} \
    --ec2-tag-filters {{Key=Name,Type=KEY_AND_VALUE,Value=My_CodeDeployDemo}} \
    --new-deployment-group-name {{My_WordPress_DepGroup}} \
    --service-role-arn {{arn:aws:iam::80398EXAMPLE:role/CodeDeployDemo-2}}
```
This command produces no output.
For more information, see [Change deployment group settings with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-groups-edit.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [UpdateDeploymentGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/update-deployment-group.html) in *AWS CLI Command Reference*.
