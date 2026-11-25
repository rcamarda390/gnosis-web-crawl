---
title: "Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars-4.md
---

# Configuring environment variables for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring environment variables for the AWS CLI: AWS CLI supported environment variables (cont. 2).

## AWS CLI supported environment variables (cont. 2)

AWS_CLI_AUTO_PROMPT
Enables the auto-prompt for the AWS CLI version 2. There are two settings that can be used:
+ on uses the full auto-prompt mode each time you attempt to run an aws command. This includes pressing ENTER after both a complete command or incomplete command.
+ on-partial uses partial auto-prompt mode. If a command is incomplete or cannot be run due to client-side validation errors, auto-prompt is used. This mode is useful if you have pre-existing scripts, runbooks, or you only want to be auto-prompted for commands you are unfamiliar with rather than prompted on every command.
If defined, this environment variable overrides the value for the cli\_auto\_prompt profile setting. You can override this environment variable by using the --cli-auto-prompt and --no-cli-auto-prompt command line parameters.
For information on the AWS CLI version 2 auto-prompt feature, see [Enabling and using command prompts in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-prompting.md).

AWS_CLI_FILE_ENCODING
Specifies the encoding used for text files. By default encoding matches your locale. To set encoding different from the locale, use the aws_cli_file_encoding environment variable. For example, if you use Windows with default encoding CP1252, setting aws_cli_file_encoding=UTF-8 sets the CLI to open text files using UTF-8.

AWS_CLI_HISTORY_FILE
Overrides the default location for storing command history when the cli_history feature is enabled. The default path is ~/.aws/cli/history/history.db. You can use this variable to specify an alternative storage location.

## AWS CLI supported environment variables (cont. 3)

AWS_CLI_S3_MV_VALIDATE_SAME_S3_PATHS
If the source and destination buckets are the same when using the s3 mv command, the source file or object can be moved onto itself, which can result in accidental deletion of your source file or object. The AWS_CLI_S3_MV_VALIDATE_SAME_S3_PATHS environment variable and --validate-same-s3-paths option specifies whether to validate your access point ARNs or access point aliases in your Amazon S3 source or destination URIs.
Path validation for s3 mv requires additional API calls.

AWS_S3_DISABLE_EXPRESS_SESSION_AUTH
Whether to disable S3 Express session authentication. The value must be a boolean. Defaults to false. If set to true, the client will NOT use S3 Express session authentication.
If defined, this environment variable overrides the value for the profile S3 setting disable_s3_express_session_auth.

AWS_CONFIG_FILE
Specifies the location of the file that the AWS CLI uses to store configuration profiles. The default path is ~/.aws/config.
You can't specify this value in a named profile setting or by using a command line parameter.

AWS_DATA_PATH
A list of additional directories to check outside of the built-in search path of ~/.aws/models when loading AWS CLI data. Setting this environment variable indicates additional directories to check first before falling back to the built-in search path. Multiple entries should be separated with the os.pathsep character, which is : on Linux or macOS and ; on Windows.

AWS_DEFAULT_OUTPUT
Specifies the [output format](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output.md) to use.
If defined, this environment variable overrides the value for the profile setting output. You can override this environment variable by using the --output command line parameter.
