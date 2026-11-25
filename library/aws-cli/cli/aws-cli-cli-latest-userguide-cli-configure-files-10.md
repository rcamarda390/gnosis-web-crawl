---
title: "Configuration and credential file settings in the AWS CLI: Supported config file settings"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI: Supported config file settings."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-11.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI: Supported config file settings.

## Supported config file settings

<a name="cli-configure-files-settings"></a>

Topics
+ Global settings
+ S3 Custom command settings

The following settings are supported in the config file. The values listed in the specified (or default) profile are used unless they are overridden by the presence of an environment variable with the same name, or a command line option with the same name. For more information on what order settings take precendence, see [Configuring settings for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-configure.md)

## Global settings

<a name="cli-configure-files-global"></a>

** account_id_endpoint_mode **
Specifies whether to use AWS account-based endpoint IDs for calls to supported AWS services. For more information on account-based endpoints, see [Account-based endpoints](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).
This setting can be set to the following:
+ (default) preferred – The endpoint should include account ID if available.
+ disabled – A resolved endpoint doesn't include account ID.
+ required – The endpoint must include account ID. If the account ID isn't available, the SDK throws an error.
Can be overridden by the AWS\_ACCOUNT\_ID\_ENDPOINT\_MODE environment variable. To use account-based endpoints, the ID must be set in the AWS\_ACCOUNT\_ID environment variable or aws\_account\_id setting.

```
account_id_endpoint_mode = {{preferred}}
```
Endpoint precedence
Endpoint configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. The AWS CLI checks these endpoint settings in a particular order, and uses the endpoint setting with the highest precedence. For the endpoint precedence list, see [Endpoint configuration and settings precedence](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).

** aws_access_key_id **
Specifies the AWS access key used as part of the credentials to authenticate the command request. Although this can be stored in the config file, we recommend that you store this in the credentials file.
Can be overridden by the AWS_ACCESS_KEY_ID environment variable. You can't specify the access key ID as a command line option.

```
aws_access_key_id = {{AKIAIOSFODNN7EXAMPLE}}
```
