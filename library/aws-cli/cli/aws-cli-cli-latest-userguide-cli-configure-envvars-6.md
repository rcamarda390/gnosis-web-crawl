---
title: "Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 8)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 8)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars-7.md
---

# Configuring environment variables for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 8).

## AWS CLI supported environment variables (cont. 8)

AWS_REQUEST_CHECKSUM_CALCULATION
Specifies when a checksum is calculated for request payloads, and has the following options:
+ when_supported – (Default) The request payload checksum is calculated when an operation either specifies a checksum algorithm in its service model or requires request checksums.
+ when_required – The request payload checksum is calculated when an operation requires request checksums or when a user provides a requestAlgorithmMember that is modeled by the AWS service.
If defined, this environment variable overrides the value for the profiles setting [request_checksum_calculation](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).

AWS_RESPONSE_CHECKSUM_VALIDATION
Specifies when checksum validation is performed for response payloads, and has the following options:
+ when_supported – (Default) The response payload checksum validation is performed when an operation specifies a response algorithm in its service model that the AWS CLI supports.
+ when_required – The response payload checksum validation is performed when an operation specifies a response algorithm in its service model that the AWS CLI supports, and you set the modeled requestValidationModeMember to ENABLED in the operation input.
If defined, this environment variable overrides the value for the profiles setting [response_checksum_validation](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).

[AWS_RETRY_MODE](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md)
Specifies which retry mode AWS CLI uses. There are three retry modes available: legacy (default), standard, and adaptive. For more information on retries, see [AWS CLI retries in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-retries.md).
If defined, this environment variable overrides the value for the profiles setting retry_mode.

## AWS CLI supported environment variables (cont. 9)

AWS_ROLE_ARN
Specifies the Amazon Resource Name (ARN) of an IAM role with a web identity provider that you want to use to run the AWS CLI commands.
Used with the AWS_WEB_IDENTITY_TOKEN_FILE and AWS_ROLE_SESSION_NAME environment variables.
If defined, this environment variable overrides the value for the profile setting [role_arn](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md). You can't specify a role session name as a command line parameter.
This environment variable only applies to an assumed role with web identity provider it does not apply to the general assume role provider configuration.
For more information on using web identities, see [Assume role with web identity](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md).

AWS_ROLE_SESSION_NAME
Specifies the name to attach to the role session. This value is provided to the RoleSessionName parameter when the AWS CLI calls the AssumeRole operation, and becomes part of the assumed role user ARN:  arn:aws:sts::{{123456789012}}:assumed-role/{{role_name}}/{{role_session_name}}. This is an optional parameter. If you do not provide this value, a session name is generated automatically. This name appears in AWS CloudTrail logs for entries associated with this session.
If defined, this environment variable overrides the value for the profile setting [role_session_name](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).
Used with the AWS_ROLE_ARN and AWS_WEB_IDENTITY_TOKEN_FILE environment variables.
For more information on using web identities, see [Assume role with web identity](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md).
This environment variable only applies to an assumed role with web identity provider it does not apply to the general assume role provider configuration.
