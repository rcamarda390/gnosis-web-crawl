---
title: "Command line options in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Command line options in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options-2.md
---

# Command line options in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Command line options in the AWS CLI.

In the AWS CLI, command line options are global parameters you can use to override the default configuration settings, any corresponding profile setting, or environment variable setting for that single command. You can't use command line options to directly specify credentials, although you can specify which profile to use.

Topics
+ How to use command line options
+ AWS CLI supported global command line options
+ Common uses of command line options

## How to use command line options

<a name="cli-configure-options-how"></a>

Most command line options are simple strings, such as the profile name profile1 in the following example:

```
$ aws s3 ls --profile {{profile1}}
amzn-s3-demo-bucket1
amzn-s3-demo-bucket2
...
```

Each option that takes an argument requires a space or equals sign (=) separating the argument from the option name. If the argument value is a string that contains a space, you must use quotation marks around the argument. For details on argument types and formatting for parameters, see [Specifying parameter values in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters.md).

## AWS CLI supported global command line options

<a name="cli-configure-options-list"></a>

In the AWS CLI you can use the following command line options to override the default configuration settings, any corresponding profile setting, or environment variable setting for that single command.

--ca-bundle 
Specifies the certificate authority (CA) certificate bundle to use when verifying SSL certificates.
If defined, this option overrides the value for the profile setting ca\_bundle and the AWS\_CA\_BUNDLE environment variable.

--cli-auto-prompt
Enables auto-prompt mode for a single command. As the following examples show, you can specify it at any point.

```
$ aws --cli-auto-prompt
$ aws dynamodb --cli-auto-prompt
$ aws dynamodb describe-table --cli-auto-prompt
```
This option overrides the aws\_cli\_auto\_prompt environment variable and the cli\_auto\_prompt profile setting.
For information on the AWS CLI version 2 auto-prompt feature, see [Enabling and using command prompts in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-prompting.md).

--cli-binary-format
Specifies how the AWS CLI version 2 interprets binary input parameters. It can be one of the following values:
+ base64 – This is the default value. An input parameter that is typed as a binary large object (BLOB) accepts a base64-encoded string. To pass true binary content, put the content in a file and provide the file's path and name with the fileb:// prefix as the parameter's value. To pass base64-encoded text contained in a file, provide the file's path and name with the file:// prefix as the parameter's value.
+ raw-in-base64-out – Default for the AWS CLI version 1. If the setting's value is raw-in-base64-out, files referenced using the file:// prefix is read as text and then the AWS CLI attempts to encode it to binary.
This overrides the cli\_binary\_format file configuration setting.
