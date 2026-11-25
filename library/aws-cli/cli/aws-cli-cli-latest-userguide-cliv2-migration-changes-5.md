---
title: "New features and changes in the AWS CLI version 2: Improved handling of CloudFormation deployments that result in no cha"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use New features and changes in the AWS CLI version 2: Improved handling of CloudFormation deployments that result in no cha."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cliv2-migration-changes-6.md
---

# New features and changes in the AWS CLI version 2

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration-changes.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use New features and changes in the AWS CLI version 2: Improved handling of CloudFormation deployments that result in no cha.

## Improved handling of CloudFormation deployments that result in no changes

<a name="cliv2-migration-cfn"></a>

By default in the AWS CLI version 1, if you deploy a CloudFormation template that results in no changes, the AWS CLI returns a failed error code. This causes problems if you don't consider that to be an error and you want your script to continue. You can work around this in the AWS CLI version 1 by adding the flag -–no-fail-on-empty-changeset, which returns 0.

Since this is a common use case, the AWS CLI version 2 defaults to returning a successful exit code of 0 when there is no change caused by a deployment and the operation returns an empty changeset.

To revert to the original behavior, add the flag --fail-on-empty-changeset.

## Changed default behavior for Regional Amazon S3 endpoint for us-east-1 Region

<a name="cliv2-migration-s3-regional-endpoint"></a>

When you configure theAWS CLI version 1 to use the us-east-1 Region, the AWS CLI uses the global s3.amazonaws.com endpoint that is physically hosted in the us-east-1 Region. The AWS CLI version 2 uses the true Regional endpoint s3.us-east-1.amazonaws.com when that Region is specified. To force the AWS CLI version 2 to use the global endpoint, you can set the Region for a command to aws-global.

## Changed default behavior for Regional AWS STS endpoints

<a name="cliv2-migration-sts-regional-endpoint"></a>

By default, the AWS CLI version 2 sends all AWS Security Token Service (AWS STS) API requests to the Regional endpoint for the currently configured AWS Region.

By default, any release before 1.42.0 for AWS CLI version 1 sends AWS STS requests to the global AWS STS endpoint. You can control this default behavior in version 1 by using the [sts_regional_endpoints](https://docs.aws.amazon.com/cli/v1/userguide/cli-configure-files.html#cli-config-sts_regional_endpoints) setting.

Any releases on or after 1.42.0 uses the Regional endpoint as the default, if you are migrating to AWS CLI version 2 from these newer releases this behavior remains unchanged.

## ecr get-login removed and replaced with ecr get-login-password

<a name="cliv2-migration-ecr-get-login"></a>

The AWS CLI version 2 replaces the command aws ecr get-login with the aws ecr get-login-password command that improves automated integration with container authentication.

The aws ecr get-login-password command reduces the risk of exposing your credentials in the process list, shell history, or other log files. It also improves compatibility with the docker login command for better automation.

The aws ecr get-login-password command is available in the AWS CLI version 1.17.10 and later, and the AWS CLI version 2. The earlier aws ecr get-login command is still available in the AWS CLI version 1 for backward compatibility.

With the aws ecr get-login-password command, you can replace the following code that retrieves a password.

```
$ (aws ecr get-login --no-include-email)
```

To reduce the risk of exposing the password to the shell history or logs, use the following example command instead. In this example, the password is piped directly to the docker login command, where it is assigned to the password parameter by the --password-stdin option.

```
$ aws ecr get-login-password | docker login --username AWS {{--password-stdin}} MY-REGISTRY-URL
```

For more information, see [aws ecr get-login-password](https://docs.aws.amazon.com/cli/latest/reference/ecr/get-login-password.html) in the *AWS CLI version 2 Reference Guide*.
