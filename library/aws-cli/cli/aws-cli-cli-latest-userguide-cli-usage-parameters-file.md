---
title: "Loading a parameter from a file in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-file.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Loading a parameter from a file in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-file-2.md
---

# Loading a parameter from a file in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-file.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Loading a parameter from a file in the AWS CLI.

Some parameters expect file names as arguments, from which the AWS CLI loads the data. Other parameters enable you to specify the parameter value as either text typed on the command line or read from a file. Whether a file is required or optional, you must encode the file correctly so that the AWS CLI can understand it. The file's encoding must match the reading system's default locale. You can determine this by using the Python locale.getpreferredencoding() method.

This method is for loading a file for a single parameter. For information on loading multiple parameters with a single file, see [AWS CLI skeletons and input files in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-skeleton.md).

Note
By default, Windows PowerShell outputs text as UTF-16, which conflicts with the UTF-8 encoding used by JSON files and many Linux systems. We recommend that you use -Encoding ascii with your PowerShell Out-File commands to ensure the AWS CLI can read the resulting file.

Topics
+ How to load a parameter from a file
+ Binary files
+ Loading a file as a shorthand syntax value

## How to load a parameter from a file

<a name="cli-usage-parameters-file-how"></a>

Sometimes it's convenient to load a parameter value from a file instead of trying to type it all as a command line parameter value, such as when the parameter is a complex JSON string. To specify a file that contains the value, specify a file URL in the following format.

```
file://{{complete/path/to/file}}
```
+ The first two slash '/' characters are part of the specification. If the required path begins with a '/', the result is three slash characters: file://{{/folder/file}}.
+ The URL provides the path to the file that contains the actual parameter content.
+ When using files with spaces or special characters, follow the [quoting and escaping rules](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) for your terminal.

The file paths in the following examples are interpreted to be relative to the current working directory.

#### [ Linux or macOS ]

```
// Read from a file in the current directory
$ aws ec2 describe-instances --filters {{file://filter.json}}

// Read from a file in /tmp
$ aws ec2 describe-instances --filters {{file:///tmp/filter.json}}

// Read from a file with a filename with whitespaces
$ aws ec2 describe-instances --filters {{'file://filter content.json'}}
```

#### [ Windows command prompt ]

```
// Read from a file in C:\temp
C:\> aws ec2 describe-instances --filters {{file://C:\temp\filter.json}}

// Read from a file with a filename with whitespaces
C:\> aws ec2 describe-instances --filters {{"file://C:\temp\filter content.json"}}
```

The file:// prefix option supports Unix-style expansions, including "~/", "./", and "../". On Windows, the "~/" expression expands to your user directory, stored in the %USERPROFILE% environment variable. For example, on Windows 10 you would typically have a user directory under %USERPROFILE%.

You must still escape JSON documents that are embedded as the value of another JSON document.

## How to load a parameter from a file (cont. 1)

```
$ aws sqs create-queue --queue-name my-queue --attributes {{file://attributes.json}}
```

attributes.json

```
{
  "RedrivePolicy": "{{{\}}"deadLetterTargetArn{{\}}":{{\}}"arn:aws:sqs:us-west-2:0123456789012:deadletter{{\}}", {{\}}"maxReceiveCount{{\}}":{{\}}"5{{\}}"}"
}
```
