---
title: "Configuration and credential file settings in the AWS CLI: Global settings (cont. 11)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI: Global settings (cont. 11)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-17.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI: Global settings (cont. 11).

## Global settings (cont. 11)

response_checksum_validation
Specifies when checksum validation is performed for response payloads, and has the following options:
+ when_supported – (Default) The response payload checksum validation is performed when an operation specifies a response algorithm in its service model that the AWS CLI supports.
+ when_required – The response payload checksum validation is performed when an operation specifies a response algorithm in its service model that the AWS CLI supports, and you set the modeled requestValidationModeMember to ENABLED in the operation input.

```
response_checksum_validation = {{when_supported}}
```
The environment variable [AWS_RESPONSE_CHECKSUM_VALIDATION](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) overrides this setting.

retry\_mode
Specifies which retry mode AWS CLI uses. There are three retry modes available: standard (default), legacy (default), and adaptive. For more information on retries, see [AWS CLI retries in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-retries.md).
You can override this value by using the AWS_RETRY_MODE environment variable.

```
retry_mode = {{standard}}
```

role\_arn
Specifies the Amazon Resource Name (ARN) of an IAM role that you want to use to run the AWS CLI commands. You must also specify one of the following parameters to identify the credentials that have permission to assume this role:
+ source\_profile
+ credential\_source

```
role_arn = arn:aws:iam::{{123456789012}}:role/{{role-name}}
```
The environment variable [AWS_ROLE_ARN](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) overrides this setting.
For more information on using web identities, see [Assume role with web identity](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md).

## Global settings (cont. 12)

role\_session\_name
Specifies the name to attach to the role session. This value is provided to the RoleSessionName parameter when the AWS CLI calls the AssumeRole operation, and becomes part of the assumed role user ARN:  arn:aws:sts::{{123456789012}}:assumed-role/{{role_name}}/{{role_session_name}}. This is an optional parameter. If you do not provide this value, a session name is generated automatically. This name appears in AWS CloudTrail logs for entries associated with this session.

```
role_session_name = {{maria_garcia_role}}
```
The environment variable [AWS_ROLE_SESSION_NAME](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) overrides this setting.
For more information on using web identities, see [Assume role with web identity](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md).

services
Specifies the service configuration to use for your profile.

```
[profile {{dev-s3-specific-and-global}}]
endpoint_url = {{http://localhost:1234}}
services = {{s3-specific}}

[services {{s3-specific}}]
s3 =
  endpoint_url = {{http://localhost:4567}}
```
For more information on the services section, see Section type: services.
The environment variable [AWS_ROLE_SESSION_NAME](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) overrides this setting.
For more information on using web identities, see [Assume role with web identity](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-role.md).
