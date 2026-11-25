---
title: "Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 6)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 6)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars-6.md
---

# Configuring environment variables for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 6).

## AWS CLI supported environment variables (cont. 6)

AWS_IGNORE_CONFIGURED_ENDPOINT_URLS
If enabled, the AWS CLI ignores all custom endpoint configurations. Valid values are true and false. For more information, see [Set global endpoint for all AWS services](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).
Endpoint configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. For endpoint precedence, see [Endpoint configuration and settings precedence](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).
Endpoint precedence
Endpoint configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. The AWS CLI checks these endpoint settings in a particular order, and uses the endpoint setting with the highest precedence. For the endpoint precedence list, see [Endpoint configuration and settings precedence](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).

[AWS_MAX_ATTEMPTS](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md)
Specifies a value of maximum retry attempts the AWS CLI retry handler uses, where the initial call counts toward the value that you provide. For more information on retries, see [AWS CLI retries in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-retries.md).
If defined, this environment variable overrides the value for the profiles setting max_attempts.

AWS_METADATA_SERVICE_NUM_ATTEMPTS
When attempting to retrieve credentials on an Amazon EC2 instance that has been configured with an IAM role, the AWS CLI attempts to retrieve credentials once from the instance metadata service before stopping. If you know your commands will run on an Amazon EC2 instance, you can increase this value to make AWS CLI retry multiple times before giving up.

## AWS CLI supported environment variables (cont. 7)

AWS_METADATA_SERVICE_TIMEOUT
The number of seconds before a connection to the instance metadata service should time out. When attempting to retrieve credentials on an Amazon EC2 instance that is configured with an IAM role, a connection to the instance metadata service times out after 1 second by default. If you know you're running on an Amazon EC2 instance with an IAM role configured, you can increase this value if needed.

[AWS_PAGER](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md)
Specifies the pager program used for output. By default, AWS CLI version 2 returns all output through your operating system’s default pager program.
To disable all use of an external paging program, set the variable to an empty string.
If defined, this environment variable overrides the value for the profile setting cli_pager.

[AWS_PROFILE](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md)
Specifies the name of the AWS CLI profile with the credentials and options to use. This can be the name of a profile stored in a credentials or config file, or the value default to use the default profile.
If defined, this environment variable overrides the behavior of using the profile named [default] in the configuration file. You can override this environment variable by using the --profile command line parameter.

AWS_REGION
The AWS SDK compatible environment variable that specifies the AWS Region to send the request to.
If defined, this environment variable overrides the values in the environment variable AWS_DEFAULT_REGION and the profile setting region. You can override this environment variable by using the --region command line parameter.
