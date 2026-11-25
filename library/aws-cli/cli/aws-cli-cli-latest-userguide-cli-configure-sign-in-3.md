---
title: "Login for AWS local development using console credentials: Generated configuration file"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Login for AWS local development using console credentials: Generated configuration file."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sign-in.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-sign-in-2.md
---

# Login for AWS local development using console credentials

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Login for AWS local development using console credentials: Generated configuration file.

## Generated configuration file

<a name="cli-configure-sign-in-generated-config"></a>

These steps result in creating the default profile in the config file that looks like the following:

```
[default]
login_session = arn:aws:iam::{{0123456789012}}:{{user/username}}
region = us-east-1
```

## Run a command with your profile

<a name="cli-configure-sign-in-with-profile"></a>

Once signed in, you can use your credentials to invoke AWS CLI commands with the associated profile. The following example calls the get-caller-identity command using the default profile:

```
$ aws sts get-caller-identity
```

To sign in to a specific session, use the --profile option.

```
$ aws sts get-caller-identity --profile {{my}}-dev-profile
```

The AWS CLI and SDKs will automatically refresh the cached credentials every 15 minutes as needed. The overall session will be valid for up to the set session duration of the IAM principal (maximum of 12 hours), after which you must run aws login again.

## Sign out of your session using the aws logout command

<a name="cli-configure-sign-in-sign-out"></a>

When you are done using your session, you can let your credentials expire, or run the aws logout command to delete your cached credentials. If no profile is specified on the command line or in the AWS_PROFILE environment variable, the command signs you out of your default profile. The following example signs you out of your default profile.

```
$ aws logout
```

To sign out of a specific session, use the --profile option.

```
$ aws logout --profile {{my}}-dev-profile
```

To sign out of all profiles that use login credentials, use the --all option.

```
$ aws logout --all
```

## Cached Credentials

<a name="cli-configure-sign-in-sharing-login-creds"></a>

The temporary cached credentials, as well as the metadata required to refresh them are stored by default in ~/.aws/login/cache on Linux and macOS, or %USERPROFILE%\.aws\login\cache on Windows.

To store the short-term credentails cache in an alternative location, set the AWS_LOGIN_CACHE_DIRECTORY environment variable.

#### Sharing Login credentials as process credentials
<a name="cli-configure-sign-in-cached-credentials"></a>

Older versions of the AWS SDKs or other development tools may not support console credentials yet. As a workaround, you can configure the AWS CLI to serve as a process credentials provider. The CLI will continue to refresh the credentials as needed, while sharing them with tools configured to use the credential\_process profile.

In this example, use the AWS CLI to login first for profile signin:

```
$ aws login --profile signin
```

Then, manually configure a profile with the credential\_process option, which points back at the signin profile. Now you can configure SDKs or tools to use the process profile, which will invoke the CLI to share the credentials from the signin profile.

```
[profile signin]
login_session = arn:aws:iam::{{0123456789012}}:{{user/username}}
region = us-east-1

[profile process]
credential_process = aws configure export-credentials --profile signin --format process
region = us-east-1
```

## Related resources

<a name="cli-configure-sign-in-resources"></a>

Additional resources are as follows.
+ [Installing or updating to the latest version of the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-install.md)
+ [aws login in the AWS CLI version 2 Reference](https://docs.aws.amazon.com/cli/latest/reference/)
+ [aws logout in the AWS CLI version 2 Reference](https://docs.aws.amazon.com/cli/latest/reference/)
