---
title: "Configuring environment variables for the AWS CLI: AWS CLI supported environment variables"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring environment variables for the AWS CLI: AWS CLI supported environment variables."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars-3.md
---

# Configuring environment variables for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring environment variables for the AWS CLI: AWS CLI supported environment variables.

## AWS CLI supported environment variables

<a name="envvars-list"></a>

The AWS CLI supports the following environment variables.

AWS_ACCESS_KEY_ID
Specifies an AWS access key associated with an IAM account.
If defined, this environment variable overrides the value for the profile setting aws_access_key_id. You can't specify the access key ID by using a command line option.

AWS_ACCOUNT_ID
Specifies the AWS account-based endpoint ID to use for calls to supported AWS services. For more information on account-based endpoints, see [Account-based endpoints](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).
This setting overrides the aws\_account\_id setting. The AWS\_ACCOUNT\_ID\_ENDPOINT\_MODE environment variable or account\_id\_endpoint\_mode setting must be set to preferred or required to use this setting.
Endpoint precedence
Endpoint configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. The AWS CLI checks these endpoint settings in a particular order, and uses the endpoint setting with the highest precedence. For the endpoint precedence list, see [Endpoint configuration and settings precedence](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).

## AWS CLI supported environment variables (cont. 1)

AWS_ACCOUNT_ID_ENDPOINT_MODE
Specifies whether to use AWS account-based endpoint IDs for calls to supported AWS services. For more information on account-based endpoints, see [Account-based endpoints](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).
This setting can be set to the following:
+ (default) preferred – The endpoint should include account ID if available.
+ disabled – A resolved endpoint doesn't include account ID.
+ required – The endpoint must include account ID. If the account ID isn't available, the SDK throws an error.
This setting overrides the account\_id\_endpoint\_mode setting. To use account-based endpoints, the ID must be set in the AWS\_ACCOUNT\_ID environment variable or aws\_account\_id setting.
Endpoint precedence
Endpoint configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. The AWS CLI checks these endpoint settings in a particular order, and uses the endpoint setting with the highest precedence. For the endpoint precedence list, see [Endpoint configuration and settings precedence](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).

AWS_CA_BUNDLE
Specifies the path to a certificate bundle to use for HTTPS certificate validation.
If defined, this environment variable overrides the value for the profile setting ca\_bundle. You can override this environment variable by using the --ca-bundle command line parameter.
