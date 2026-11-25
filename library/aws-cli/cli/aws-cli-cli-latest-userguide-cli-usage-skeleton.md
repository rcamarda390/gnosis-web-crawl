---
title: "AWS CLI skeletons and input files in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-skeleton.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS CLI skeletons and input files in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-skeleton-2.md
---

# AWS CLI skeletons and input files in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-skeleton.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS CLI skeletons and input files in the AWS CLI.

Most of the AWS CLI commands accept importing parameter inputs from a file. These templates can be generated using the generate-cli-skeleton option and then be imported using the --cli-input-json and --cli-input-yaml parameters.

Topics
+ About AWS CLI skeletons and input files
+ Generate and import a command skeleton
+ Combining input files and command line parameters

## About AWS CLI skeletons and input files

<a name="cli-usage-skeleton-about"></a>

Most of the AWS Command Line Interface (AWS CLI) commands support the ability to accept parameter inputs from a file using the --cli-input-json and --cli-input-yaml parameters.

Those same commands use the --generate-cli-skeleton parameter to generate a file in either JSON or YAML format with all of the parameters that you can edit and fill in. Then you can run the command with the --cli-input-json or --cli-input-yaml parameter and point to the filled-in file.

Important
Custom AWS CLI commands, such as the [aws s3 commands](https://docs.aws.amazon.com/cli/latest/reference/s3/index.html) don't support either the --generate-cli-skeleton or --cli-input-json and --cli-input-yaml parameters described in this topic. To check if a specific command supports these parameters, run the [help command](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-help.md) for the command you want to use or refer to the [AWS CLI version 2 reference guide](https://docs.aws.amazon.com/cli/latest/reference/index.html).

The --generate-cli-skeleton generates and displays a parameter template that you can customize and use as input on a command. The generated template includes all of the parameters that the command supports.

The --generate-cli-skeleton parameter accepts one of the following values:
+ input – The generated template includes all input parameters formatted as JSON. This is the default value.
+ yaml-input – The generated template includes all input parameters formatted as YAML.
+ output – The generated template includes all output parameters formatted as JSON. You can't currently request the output parameters as YAML.

## About AWS CLI skeletons and input files (cont. 1)

Because the AWS CLI is essentially a "wrapper" around the service's API, the skeleton file expects you to reference all parameters by their underlying API parameter names. This is likely different from the AWS CLI parameter name. For example, an AWS CLI parameter named user-name might map to the AWS service's API parameter named UserName (notice the altered capitalization and missing dash). We recommend that you use the --generate-cli-skeleton option to generate the template with the "correct" parameter names to avoid errors. You can reference the API Reference Guide for the service to see the expected parameter names. You can delete any parameters from the template that are not required and for which you don't want to supply a value.

For example, if you run the following command, it generates the parameter template for the Amazon Elastic Compute Cloud (Amazon EC2) command run-instances.

#### [ JSON ]

The following example shows how to generate a template formatted in JSON by using the default value (input) for the --generate-cli-skeleton parameter.

```bash
$ aws ec2 run-instances --generate-cli-skeleton
```
