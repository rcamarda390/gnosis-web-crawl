---
title: "CodeDeploy examples using AWS CLI: stop-deployment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: stop-deployment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-21.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: stop-deployment.

## stop-deployment

<a name="codedeploy_StopDeployment_cli_topic"></a>

The following code example shows how to use stop-deployment.

AWS CLI
To attempt to stop a deployment
The following stop-deployment example attempts to stop an in-progress deployment that is associated with the user's AWS account.
aws deploy stop-deployment --deployment-id d-A1B2C3111
Output:

```
{
    "status": "Succeeded",
    "statusMessage": "No more commands will be scheduled for execution in the deployment instances"
}
```
For more information, see [Stop a deployment with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployments-stop.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [StopDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/stop-deployment.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="codedeploy_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a resource (application)
The following tag-resource example adds two tags with keys Name and Type, and values testName and testType to an application named testApp in CodeDeploy.

```
aws deploy tag-resource \
    --resource-arn  {{arn:aws:codedeploy:us-west-2:123456789012:application:testApp}} \
    --tags {{Key=Name,Value=testName}} {{Key=Type,Value=testType}}
```
This command produces no output.
For more information, see [Tagging instances for deployment groups in CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-tagging.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/tag-resource.html) in *AWS CLI Command Reference*.

## uninstall

<a name="codedeploy_Uninstall_cli_topic"></a>

The following code example shows how to use uninstall.

AWS CLI
To uninstall an on-premises instance
The following uninstall example uninstalls the AWS CodeDeploy Agent from the on-premises instance and removes the on-premises configuration file from the instance. It doesn't deregister the instance in AWS CodeDeploy, nor disassociate any on-premises instance tags in AWS CodeDeploy from the instance, nor delete the IAM user that is associated with the instance.

```
aws deploy uninstall
```
This command produces no output.
For more information, see [Automatically uninstall the CodeDeploy agent and remove the configuration file from an on-premises instance](https://docs.aws.amazon.com/codedeploy/latest/userguide/on-premises-instances-operations-uninstall-agent.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [Uninstall](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/uninstall.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="codedeploy_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from a resource (application)
The following untag-resource example removes two tags with keys Name and Type from an application named testApp in CodeDeploy.

```
aws deploy untag-resource \
    --resource-arn  {{arn:aws:codedeploy:us-west-2:123456789012:application:testApp}} \
    --tag-keys {{Name}} {{Type}}
```
This command produces no output.
For more information, see [Tagging instances for deployment groups in CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-tagging.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/untag-resource.html) in *AWS CLI Command Reference*.
