---
title: "Command line options in the AWS CLI: AWS CLI supported global command line options (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Command line options in the AWS CLI: AWS CLI supported global command line options (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options-4.md
---

# Command line options in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Command line options in the AWS CLI: AWS CLI supported global command line options (cont. 3).

## AWS CLI supported global command line options (cont. 3)

```
$ aws s3 ls --endpoint-url {{http://localhost:4567}}
```
Endpoint precedence
Endpoint configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. The AWS CLI checks these endpoint settings in a particular order, and uses the endpoint setting with the highest precedence. For the endpoint precedence list, see [Endpoint configuration and settings precedence](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-endpoints.md).

--no-cli-auto-prompt
Disables auto-prompt mode for a single command.

```
$ aws dynamodb describe-table --table-name Table1 --no-cli-auto-prompt
```
This option overrides the aws\_cli\_auto\_prompt environment variable and the cli\_auto\_prompt profile setting.
For information on the AWS CLI version 2 auto-prompt feature, see [Enabling and using command prompts in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-prompting.md).

--no-cli-pager
A Boolean switch that disables using a pager for the output of the command.

--no-paginate
A Boolean switch that disables the multiple calls the automatically AWS CLI makes to receive all command results that creates pagination of the output. This means only the first page of your output is displayed.

--no-sign-request
A Boolean switch that disables signing the HTTP requests to the AWS service endpoint. This prevents credentials from being loaded.

## AWS CLI supported global command line options (cont. 4)

--no-verify-ssl
By default, the AWS CLI uses SSL when communicating with AWS services. For each SSL connection and call, the AWS CLI verifies the SSL certificates. Using this option overrides the default behavior of verifying SSL certificates.
This option is not best practice. If you use --no-verify-ssl, your traffic between your client and AWS services is no longer secured. This means your traffic is a security risk and vulnerable to man-in-the-middle exploits. If you're having issues with certificates, it's best to resolve those issues instead. For certificate troubleshooting steps, see [SSL certificate errors](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting.md).

--output 
Specifies the output format to use for this command. You can specify any of the following values:
+ [json](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output is formatted as a [JSON](https://json.org/) string.
+  [yaml](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output is formatted as a [YAML](https://yaml.org/) string.
+ [yaml-stream](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output is streamed and formatted as a [YAML](https://yaml.org/) string. Streaming allows for faster handling of large data types.
+ [text](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output is formatted as multiple lines of tab-separated string values. This can be useful to pass the output to a text processor, like grep, sed, or awk.
+ [table](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output is formatted as a table using the characters \+\|- to form the cell borders. It typically presents the information in a "human-friendly" format that is much easier to read than the others, but not as programmatically useful.
+ [off](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output suppresses all command output to stdout. This is useful in automation scripts and CI/CD pipelines where you only need to check the command's exit code without processing the output.
