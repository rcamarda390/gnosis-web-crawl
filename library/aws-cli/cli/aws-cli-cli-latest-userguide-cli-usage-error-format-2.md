---
title: "Structured error output in the AWS CLI: Table format"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-error-format.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Structured error output in the AWS CLI: Table format."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-error-format.md
---

# Structured error output in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-error-format.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Structured error output in the AWS CLI: Table format.

## Table format

<a name="cli-error-format-table"></a>

The table format uses the same formatter as successful command output.

Example: Nonexistent Lambda function

```NONE
------------------------------------------------------------------------------------------------------------------------------------|
|                                                              error                                                                 |
+----------------------------+--------------------------------------------------------------------------------------------------+------+
|            Code            |                              Message                                                             | Type |
+----------------------------+--------------------------------------------------------------------------------------------------+------+
|  ResourceNotFoundException |  Function not found: arn:aws:lambda:us-west-2:123456789012:function:nonexistent-function-12345   | User |
+----------------------------+--------------------------------------------------------------------------------------------------+------+
```

## Legacy format

<a name="cli-error-format-legacy"></a>

The legacy format provides the original error format without structured details. This format does not include the "An error occurred (ErrorCode):" prefix for CLI exceptions.

Example: Missing region configuration

```NONE
aws: [ERROR]: You must specify a region. You can also configure your region by running "aws configure".
```

Example: Nonexistent Lambda function

```NONE
An error occurred (ResourceNotFoundException) when calling the GetFunction operation: Function not found: arn:aws:lambda:us-west-2:123456789012:function:nonexistent-function-12345
```

Note
Errors now consistently include the aws: [ERROR]: prefix for CLI exceptions. Earlier versions did not always include this prefix.
The following exceptions always use the legacy format regardless of the configured error format:
UnknownArgumentError – Displays usage information
Keyboard interrupts (KeyboardInterrupt)

## Complete example

<a name="cli-error-format-example"></a>

The following example shows a command with JSON error formatting:

```BASH
$ aws lambda get-function \
    --function-name nonexistent-function-12345 \
    --cli-error-format json
```

Output (stderr):

```JSON
{
    "Code": "ResourceNotFoundException",
    "Message": "Function not found: arn:aws:lambda:us-west-2:123456789012:function:nonexistent-function-12345",
    "Type": "User"
}
```

The Type field is a modeled error member defined in the Lambda service's error shape. Only fields defined in the service's error model are included in the structured error output.
