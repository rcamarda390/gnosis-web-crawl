---
title: "Structured error output in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-error-format.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Structured error output in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-error-format-2.md
---

# Structured error output in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-error-format.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Structured error output in the AWS CLI.

This topic describes the structured error output formats for the AWS Command Line Interface (AWS CLI). The CLI writes errors to stderr and supports the following formats:
+ enhanced (default) – Error message with additional details displayed inline. Use for human-readable debugging.
+ json – The output is formatted as a [JSON](https://json.org/) string with all error fields. Use for automation and scripting.
+ yaml – The output is formatted as a [YAML](https://yaml.org/) string with all error fields. Use for automation and scripting.
+ text – Formats errors using the text formatter. Use for quick visual scanning.
+ table – Formats errors using the table formatter. Use for quick visual scanning.
+ legacy – Original error format without structured details. Use for backward compatibility.

## Configuring error format

<a name="cli-error-format-configuring"></a>

You can configure the error format using any of the following methods:

Command-line flag

```BASH
$ aws {{<command>}} --cli-error-format json
```

Configuration file (~/.aws/config)

```INI
[default]
cli_error_format = json
```

Environment variable

```BASH
$ export AWS_CLI_ERROR_FORMAT=yaml
```

## Error output formats

<a name="cli-error-output-formats"></a>

The following sections describe each format:

## Enhanced format (default)

<a name="cli-error-format-enhanced"></a>

The enhanced format displays error messages with additional details inline for simple values. For complex structures, the format provides a hint to use JSON or YAML.

Example: Missing region configuration

```NONE
aws: [ERROR]: An error occurred (NoRegion): You must specify a region. You can also configure your region by running "aws configure".
```

Example: Nonexistent Lambda function with additional fields

```NONE
aws: [ERROR]: An error occurred (ResourceNotFoundException) when calling the GetFunction operation: Function not found: arn:aws:lambda:us-west-2:123456789012:function:nonexistent-function-12345

Additional error details:
Type: User
```

The "Additional error details" section displays only fields that are defined in the service's error shape model. Unmodeled fields from the error response are not shown.

Example: Complex error fields

```NONE
An error occurred (TransactionCanceledException) when calling the TransactWriteItems operation: Transaction cancelled, please refer cancellation reasons for specific reasons [ConditionalCheckFailed, None]

Additional error details:
CancellationReasons: <complex value>
Use "--cli-error-format json" or another error format to see the full details.
```

## JSON format

<a name="cli-error-format-json"></a>

The JSON format provides a structured representation with all error fields.

Example: Missing region configuration

```JSON
{
    "Code": "NoRegion",
    "Message": "You must specify a region. You can also configure your region by running \"aws configure\"."
}
```

Example: Nonexistent Lambda function

```JSON
{
    "Code": "ResourceNotFoundException",
    "Message": "Function not found: arn:aws:lambda:us-west-2:123456789012:function:nonexistent-function-12345",
    "Type": "User"
}
```

## YAML format

<a name="cli-error-format-yaml"></a>

The YAML format provides a structured representation with all error fields.

Example: Missing region configuration

```YAML
Code: NoRegion
Message: You must specify a region. You can also configure your region by running "aws configure".
```

Example: Nonexistent Lambda function

```YAML
Code: ResourceNotFoundException
Message: "Function not found: arn:aws:lambda:us-west-2:123456789012:function:nonexistent-function-12345"
Type: User
```

## Text format

<a name="cli-error-format-text"></a>

The text format uses the same formatter as successful command output.

Example: Nonexistent Lambda function

```NONE
ResourceNotFoundException    Function not found: arn:aws:lambda:us-west-2:123456789012:function:nonexistent-function-12345    User
```
