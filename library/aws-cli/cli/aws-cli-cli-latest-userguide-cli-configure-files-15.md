---
title: "Configuration and credential file settings in the AWS CLI: Global settings (cont. 9)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Configuration and credential file settings in the AWS CLI: Global settings (cont. 9)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files-16.md
---

# Configuration and credential file settings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration and credential file settings in the AWS CLI: Global settings (cont. 9).

## Global settings (cont. 9)

output
Specifies the default output format for commands requested using this profile. You can specify any of the following values:
+ [json](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output is formatted as a [JSON](https://json.org/) string.
+  [yaml](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output is formatted as a [YAML](https://yaml.org/) string.
+ [yaml-stream](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output is streamed and formatted as a [YAML](https://yaml.org/) string. Streaming allows for faster handling of large data types.
+ [text](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output is formatted as multiple lines of tab-separated string values. This can be useful to pass the output to a text processor, like grep, sed, or awk.
+ [table](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output is formatted as a table using the characters \+\|- to form the cell borders. It typically presents the information in a "human-friendly" format that is much easier to read than the others, but not as programmatically useful.
+ [off](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md) – The output suppresses all command output to stdout. This is useful in automation scripts and CI/CD pipelines where you only need to check the command's exit code without processing the output.
Can be overridden by the AWS_DEFAULT_OUTPUT environment variable or the --output command line option.

```
output = {{table}}
```

parameter_validation
Specifies whether the AWS CLI client attempts to validate parameters before sending them to the AWS service endpoint.
+ true – This is the default value. If specified, the AWS CLI performs local validation of command line parameters.
+ false – If specified, the AWS CLI does not validate command line parameters before sending them to the AWS service endpoint.
This entry does not have an equivalent environment variable or command line option.

```
parameter_validation = false
```

## Global settings (cont. 10)

region
Specifies the AWS Region to send requests to for commands requested using this profile.
+ You can specify any of the Region codes available for the chosen service as listed in [AWS Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html) in the *Amazon Web Services General Reference*.
+ aws_global enables you to specify the global endpoint for services that support a global endpoint in addition to Regional endpoints, such as AWS Security Token Service (AWS STS) and Amazon Simple Storage Service (Amazon S3).
You can override this value by using the AWS_REGION environment variable, AWS_DEFAULT_REGION environment variable, or the --region command line option.

```
region = {{us-west-2}}
```

request_checksum_calculation
Specifies when a checksum is calculated for request payloads, and has the following options:
+ when_supported – (Default) The request payload checksum is calculated when an operation either specifies a checksum algorithm in its service model or requires request checksums.
+ when_required – The request payload checksum is calculated when an operation requires request checksums or when a user provides a requestAlgorithmMember that is modeled by the AWS service.

```
request_checksum_calculation = {{when_supported}}
```
The environment variable [AWS_REQUEST_CHECKSUM_CALCULATION](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md) overrides this setting.
