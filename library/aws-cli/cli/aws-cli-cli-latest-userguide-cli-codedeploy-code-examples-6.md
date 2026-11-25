---
title: "CodeDeploy examples using AWS CLI: batch-get-on-premises-instances"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: batch-get-on-premises-instances."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-7.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: batch-get-on-premises-instances.

## batch-get-on-premises-instances

<a name="codedeploy_BatchGetOnPremisesInstances_cli_topic"></a>

The following code example shows how to use batch-get-on-premises-instances.

AWS CLI
To get information about one or more on-premises instances
The following batch-get-on-premises-instances example gets information about two on-premises instances.

```
aws deploy batch-get-on-premises-instances \
    --instance-names {{AssetTag12010298EX}} {{AssetTag23121309EX}}
```
Output:

```
{
    "instanceInfos": [
        {
            "iamUserArn": "arn:aws:iam::123456789012:user/AWS/CodeDeploy/AssetTag12010298EX",
            "tags": [
                {
                    "Value": "CodeDeployDemo-OnPrem",
                    "Key": "Name"
                }
            ],
            "instanceName": "AssetTag12010298EX",
            "registerTime": 1425579465.228,
            "instanceArn": "arn:aws:codedeploy:us-west-2:123456789012:instance/AssetTag12010298EX_4IwLNI2Alh"
        },
        {
            "iamUserArn": "arn:aws:iam::123456789012:user/AWS/CodeDeploy/AssetTag23121309EX",
            "tags": [
                {
                    "Value": "CodeDeployDemo-OnPrem",
                    "Key": "Name"
                }
            ],
            "instanceName": "AssetTag23121309EX",
            "registerTime": 1425595585.988,
            "instanceArn": "arn:aws:codedeploy:us-west-2:80398EXAMPLE:instance/AssetTag23121309EX_PomUy64Was"
        }
    ]
}
```
For more information, see [Get information about multiple on-premises instances](https://docs.aws.amazon.com/codedeploy/latest/userguide/on-premises-instances-operations-view-details-multiple.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [BatchGetOnPremisesInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/batch-get-on-premises-instances.html) in *AWS CLI Command Reference*.

## continue-deployment

<a name="codedeploy_ContinueDeployment_cli_topic"></a>

The following code example shows how to use continue-deployment.

AWS CLI
To start rerouting traffic without waiting for a specified wait time to elapse.
The following continue-deployment example starts rerouting traffic from instances in the original environment that are ready to start shifting traffic to instances in the replacement environment.

```
aws deploy continue-deployment \
    --deployment-id {{"d-A1B2C3111"}} \
    --deployment-wait-type {{"READY_WAIT"}}
```
This command produces no output.
For more information, see [Create a deployment group for an EC2/On-Premises blue/green deployment (console)](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-groups-create-blue-green.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [ContinueDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/continue-deployment.html) in *AWS CLI Command Reference*.

## create-application

<a name="codedeploy_CreateApplication_cli_topic"></a>

The following code example shows how to use create-application.

AWS CLI
To create an application
The following create-application example creates an application and associates it with the user's AWS account.

```
aws deploy create-application \
    --application-name {{MyOther_App}}
```
Output:

```
{
    "applicationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Create an application with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/applications-create.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [CreateApplication](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/create-application.html) in *AWS CLI Command Reference*.
