---
title: "Configuration and credential file settings in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-2.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI.

You can save your frequently used configuration settings and credentials in files that are maintained by the AWS CLI.

The files are divided into profiles. By default, the AWS CLI uses the settings found in the profile named default. To use alternate settings, you can create and reference additional profiles.

You can override an individual setting by either setting one of the supported environment variables, or by using a command line parameter. For more information on configuration setting precedence, see [Configuring settings for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-configure.md).

Note
For information on setting up your credentials, see [Authentication and access credentials for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-authentication.md).

Topics
+ Format of the configuration and credential files
+ Where are configuration settings stored?
+ Using named profiles
+ Set and view configuration settings using commands
+ Setting new configuration and credentials command examples
+ Supported config file settings

## Format of the configuration and credential files

<a name="cli-configure-files-format"></a>

The config and credentials files are organized into sections. Sections include *profiles*, *sso-sessions*, and *services*. A section is a named collection of settings, and continues until another section definition line is encountered. Multiple profiles and sections can be stored in the config and credentials files.

These files are plaintext files that use the following format:
+ Section names are enclosed in brackets [ ] such as [default], [profile {{user1}}], and [sso-session].
+ All entries in a section take the general form of setting_name=value.
+ Lines can be commented out by starting the line with a hash character (#).

The config and credentials files contain the following section types:
+ profile
+ sso-session
+ services

## Section type: profile

<a name="cli-configure-files-format-profile"></a>

Depending on the file, profile section names use the following format:
+ Config file: [default] [profile {{user1}}]
+ Credentials file: [default] [{{user1}}]

  Do *not* use the word profile when creating an entry in the credentials file.

Each profile can specify different credentials and can also specify different AWS Regions and output formats. When naming the profile in a config file, include the prefix word "profile", but do not include it in the credentials file.

The following examples show a credentials and config file with two profiles, region, and output specified. The first *[default]* is used when you run a AWS CLI command with no profile specified. The second is used when you run a AWS CLI command with the --profile user1 parameter.

#### [ IAM Identity Center (SSO) ]

This example is for AWS IAM Identity Center. For more information, see [Configuring IAM Identity Center authentication with the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md).

Credentials file

The credentials file is not used for this authentication method.

Config file

```
[default]
sso_session = {{my-sso}}
sso_account_id = {{111122223333}}
sso_role_name = {{readOnly}}
region = {{us-west-2}}
output = {{text}}

[profile user1]
sso_session = {{my-sso}}
sso_account_id = {{444455556666}}
sso_role_name = {{readOnly}}
region = {{us-east-1}}
output = {{json}}

[sso-session {{my-sso}}]
sso_region = {{us-east-1}}
sso_start_url = {{https://my-sso-portal.awsapps.com/start}}
sso_registration_scopes = {{sso:account:access}}
```

#### [ IAM Identity Center (Legacy SSO) ]

This example is for the legacy method of AWS IAM Identity Center. For more information, see [Configuring IAM Identity Center authentication with the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sso.md).

Credentials file

The credentials file is not used for this authentication method.

Config file
