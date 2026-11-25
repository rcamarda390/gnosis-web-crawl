---
title: "CodeDeploy examples using AWS CLI: deregister-on-premises-instance"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: deregister-on-premises-instance."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-10.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: deregister-on-premises-instance.

## deregister-on-premises-instance

<a name="codedeploy_DeregisterOnPremisesInstance_cli_topic"></a>

The following code example shows how to use deregister-on-premises-instance.

AWS CLI
To deregister an on-premises instance
The following deregister-on-premises-instance example deregisters an on-premises instance with AWS CodeDeploy, but it does not delete the IAM user associated with the instance, nor does it disassociate in AWS CodeDeploy the on-premises instance tags from the instance. It also does not uninstall the AWS CodeDeploy Agent from the instance nor remove the on-premises configuration file from the instance.

```
aws deploy deregister-on-premises-instance \
    --instance-name {{AssetTag12010298EX}}
```
This command produces no output.
For more information, see [Manually deregister an on-premises instance](https://docs.aws.amazon.com/codedeploy/latest/userguide/on-premises-instances-operations-deregister-manually.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [DeregisterOnPremisesInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/deregister-on-premises-instance.html) in *AWS CLI Command Reference*.

## deregister

<a name="codedeploy_Deregister_cli_topic"></a>

The following code example shows how to use deregister.

AWS CLI
To deregister an on-premises instance
The following deregister example deregisters an on-premises instance with AWS CodeDeploy. It does not delete the IAM user that is associated with the instance. It disassociates in AWS CodeDeploy the on-premises tags from the instance. It does not uninstall the AWS CodeDeploy Agent from the instance nor remove the on-premises configuration file from the instance.

```
aws deploy deregister \
    --instance-name {{AssetTag12010298EX}} \
    --no-delete-iam-user
```
Output:

```
Retrieving on-premises instance information... DONE
IamUserArn: arn:aws:iam::80398EXAMPLE:user/AWS/CodeDeploy/AssetTag12010298EX
Tags: Key=Name,Value=CodeDeployDemo-OnPrem
Removing tags from the on-premises instance... DONE
Deregistering the on-premises instance... DONE
Run the following command on the on-premises instance to uninstall the codedeploy-agent:
aws deploy uninstall
```
For more information, see [Automatically deregister an on-premises instance](https://docs.aws.amazon.com/codedeploy/latest/userguide/on-premises-instances-operations-deregister-automatically.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [Deregister](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/deregister.html) in *AWS CLI Command Reference*.
