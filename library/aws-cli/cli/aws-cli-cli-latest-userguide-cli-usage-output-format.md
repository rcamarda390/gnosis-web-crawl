---
title: "Setting the output format in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-output-format.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Setting the output format in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format-2.md
---

# Setting the output format in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-output-format.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setting the output format in the AWS CLI.

This topic describes the different output formats for the AWS Command Line Interface (AWS CLI). The AWS CLI supports the following output formats:
+ json – The output is formatted as a [JSON](https://json.org/) string.
+  yaml – The output is formatted as a [YAML](https://yaml.org/) string.
+ yaml-stream – The output is streamed and formatted as a [YAML](https://yaml.org/) string. Streaming allows for faster handling of large data types.
+ text – The output is formatted as multiple lines of tab-separated string values. This can be useful to pass the output to a text processor, like grep, sed, or awk.
+ table – The output is formatted as a table using the characters \+\|- to form the cell borders. It typically presents the information in a "human-friendly" format that is much easier to read than the others, but not as programmatically useful.
+ off – The output suppresses all command output to stdout. This is useful in automation scripts and CI/CD pipelines where you only need to check the command's exit code without processing the output.

## How to select the output format

<a name="cli-usage-output-format-how"></a>

As explained in the [configuration](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-configure.md) topic, you can specify the output format in three ways:
+ Using the output option in a named profile in the config file – The following example sets the default output format to text.

  ```INI
  [default]
  output=text
  ```
+ Using the AWS_DEFAULT_OUTPUT environment variable – The following output sets the format to table for the commands in this command line session until the variable is changed or the session ends. Using this environment variable overrides any value set in the config file.

  ```BASH
  $ export AWS_DEFAULT_OUTPUT="table"
  ```
+ Using the --output option on the command line  – The following example sets the output of only this one command to json. Using this option on the command overrides any currently set environment variable or the value in the config file.

  ```BASH
  $ aws swf list-domains --registration-status REGISTERED --output json
  ```

Important
The output type you specify changes how the --query option operates:
If you specify --output text, the output is paginated *before* the --query filter is applied, and the AWS CLI runs the query once on *each page* of the output. Due to this, the query includes the first matching element on each page which can result in unexpected extra output. To additionally filter the output, you can use other command line tools such as head or tail.
If you specify --output json, --output yaml, or --output yaml-stream the output is completely processed as a single, native structure before the --query filter is applied. The AWS CLI runs the query only once against the entire structure, producing a filtered result that is then output.
