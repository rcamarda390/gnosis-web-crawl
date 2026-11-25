---
title: "Configuration and credential file settings in the AWS CLI: Global settings (cont. 5)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI: Global settings (cont. 5)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-14.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI: Global settings (cont. 5).

## Global settings (cont. 5)

cli_timestamp_format
Specifies the output format of timestamp values. You can specify either of the following values:
+ iso8601 – The default value for the AWS CLI version 2. If specified, the AWS CLI reformats all timestamps in the output according to [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html). ISO 8601 formatted timestamps look like the following examples. The following example demonstrates how the time is formatted by separating the date and time with a T and including a Z after the time.

  ```
  YYYY-MM-DDThh:mm:ssZ
  ```

  The following examples shows a timestamp using the previous formatting.

  ```
  2024-05-08T15:16:43Z
  ```
+ wire – The default value for the AWS CLI version 1. If specified, the AWS CLI displays all timestamp values exactly as received in the HTTP query response.
This setting does not have an equivalent environment variable or command line option. This setting does not alter timestamp inputs, only output formatting.

```
cli_timestamp_format = iso8601
```

credential\_process
Specifies an external command that the AWS CLI runs to generate or retrieve authentication credentials to use for this command. The command must return the credentials in a specific format. For more information about how to use this setting, see [Sourcing credentials with an external process in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sourcing-external.md).
This entry does not have an equivalent environment variable or command line option.

```
credential_process = {{/opt/bin/awscreds-retriever --username susan}}
```

## Global settings (cont. 6)

credential\_source
Used within Amazon EC2 instances or containers to specify where the AWS CLI can find credentials to use to assume the role you specified with the role_arn parameter. You cannot specify both source_profile and credential_source in the same profile.
This parameter can have one of three values:
+ Environment – Specifies that the AWS CLI is to retrieve source credentials from environment variables.
+ Ec2InstanceMetadata – Specifies that the AWS CLI is to use the IAM role attached to the [EC2 instance profile](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) to get source credentials.
+ EcsContainer – Specifies that the AWS CLI is to use the IAM role attached to the ECS container as source credentials.

```
credential_source = Ec2InstanceMetadata
```

duration_seconds
Specifies the maximum duration of the role session, in seconds. The value can range from 900 seconds (15 minutes) up to the maximum session duration setting for the role (which can be a maximum of 43200). This is an optional parameter and by default, the value is set to 3600 seconds.

endpoint_url
Specifies the endpoint that is used for all service requests. If this setting is used in the services section of the config file, then the endpoint is used only for the specified service. For more information, see [Set global endpoint for all AWS services](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).
The following example uses the global endpoint http://localhost:1234 and a service-specific endpoint of http://localhost:4567 for Amazon S3.
