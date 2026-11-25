---
title: "AWS AppConfig examples using AWS CLI: stop-deployment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS AppConfig examples using AWS CLI: stop-deployment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-appconfig-code-examples-14.md
---

# AWS AppConfig examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_appconfig_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS AppConfig examples using AWS CLI: stop-deployment.

## stop-deployment

<a name="appconfig_StopDeployment_cli_topic"></a>

The following code example shows how to use stop-deployment.

AWS CLI
To stop configuration deployment
The following stop-deployment example stops the deployment of an application configuration to the specified environment.

```
aws appconfig stop-deployment \
    --application-id {{339ohji}} \
    --environment-id {{54j1r29}} \
    --deployment-number {{2}}
```
Output:

```
{
    "DeploymentNumber": 0,
    "DeploymentDurationInMinutes": 0,
    "GrowthFactor": 0.0,
    "FinalBakeTimeInMinutes": 0,
    "PercentageComplete": 0.0
}
```
For more information, see [Step 5: Deploying a configuration](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-deploying.html) in the *AWS AppConfig User Guide*.
+  For API details, see [StopDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/stop-deployment.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="appconfig_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag an application
The following tag-resource example tags an application resource.

```
aws appconfig tag-resource \
    --resource-arn {{arn:aws:appconfig:us-west-2:123456789012:application/339ohji}} \
    --tags '{{{"group1" : "1"}}}'
```
This command produces no output.
For more information, see [Creating a namespace for your application in AWS AppConfig](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-namespace.html) in the *AWS AppConfig User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="appconfig_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from an application
The following untag-resource example removes the group1 tag from the specified application.

```
aws appconfig untag-resource \
    --resource-arn {{arn:aws:appconfig:us-west-2:123456789012:application/339ohji}} \
    --tag-keys '{{["group1"]}}'
```
This command produces no output.
For more information, see [Creating a namespace for your application in AWS AppConfig](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-namespace.html) in the *AWS AppConfig User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/untag-resource.html) in *AWS CLI Command Reference*.

## update-application

<a name="appconfig_UpdateApplication_cli_topic"></a>

The following code example shows how to use update-application.

AWS CLI
To update an application
The following update-application example updates the name of the specified application.

```
aws appconfig update-application \
    --application-id {{339ohji}} \
    --name {{"Example-Application"}}
```
Output:

```
{
    "Id": "339ohji",
    "Name": "Example-Application",
    "Description": "An application used for creating an example."
}
```
For more information, see [Creating a namespace for your application in AWS AppConfig](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-namespace.html) in the *AWS AppConfig User Guide*.
+  For API details, see [UpdateApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appconfig/update-application.html) in *AWS CLI Command Reference*.
