---
title: "Setting up the AWS CLI: Manually editing the credentials and config files (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-quickstart.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Setting up the AWS CLI: Manually editing the credentials and config files (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-quickstart.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-quickstart-5.md
---

# Setting up the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-quickstart.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setting up the AWS CLI: Manually editing the credentials and config files (cont. 3).

## Manually editing the credentials and config files (cont. 3)

```
[default]
region={{us-west-2}}
output={{json}}

[profile user1]
region={{us-east-1}}
output={{text}}
```

For more detailed information on authentication and credential methods see [Authentication and access credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-authentication.md).

## Using existing configuration and credentials files

<a name="getting-started-quickstart-existing"></a>

If you have existing configuration and credentials files, these can be used for the AWS CLI.

To use the config and credentials files, move them to the folder named .aws in your home directory. Where you find your home directory location varies based on the operating system, but is referred to using the environment variables %UserProfile% in Windows and $HOME or ~ (tilde) in Unix-based systems.

You can specify a non-default location for the config and credentials files by setting the AWS_CONFIG_FILE and AWS_SHARED_CREDENTIALS_FILE environment variables to another local path. See [Configuring environment variables for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) for details.

For more detailed information on configuration and credentials files, see [Configuration and credential file settings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).
