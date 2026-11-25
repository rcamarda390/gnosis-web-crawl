---
title: "Troubleshooting errors for the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Troubleshooting errors for the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-troubleshooting-2.md
---

# Troubleshooting errors for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting errors for the AWS CLI.

This section covers common errors and troubleshooting steps to follow to resolve your issue. We suggest following the general troubleshooting first.

Contents
+ General troubleshooting to try first
  + Check your AWS CLI command formatting
  + Check the AWS Region your AWS CLI command is using
  + Confirm that you're running a recent version of the AWS CLI
  + Use the --debug option
  + Enable and review the AWS CLI command history logs
  + Confirm that your AWS CLI is configured
+ Command not found errors
+ The "aws --version" command returns a different version than you installed
+ The "aws --version" command returns a version after uninstalling the AWS CLI
+ The AWS CLI processed a command with an incomplete parameter name
+ Access denied errors
+ Invalid credentials and key errors
+ Signature does not match errors
+ SSL certificate errors
+ Invalid JSON errors
+ Additional resources

## General troubleshooting to try first

<a name="tshoot-general"></a>

If you receive an error or encounter an issue with the AWS CLI, we suggest the following general tips to help you troubleshoot.

Back to top

## Check your AWS CLI command formatting

<a name="general-formatting"></a>

If you receive an error that indicates that a command doesn't exist, or that it doesn't recognize a parameter (Parameter validation failed) that the documentation says is available , then your command might be formatted incorrectly. We suggest that you check the following:
+ Check your command for spelling and formatting errors.
+ Confirm all [quotes and escaping appropriate for your terminal](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) is correct in your command.
+ Generate an [AWS CLI skeleton](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-skeleton.md) to confirm your command structure.
+ For JSON, see the additional troubleshooting for JSON values. If you're having issues with your terminal processing JSON formatting, we suggest skipping past the terminal's quoting rules by using [Blobs to pass JSON data directly to the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-types.md).

For more information on how a specific command should be structured, see the [AWS CLI version 2 reference guide](https://docs.aws.amazon.com/cli/latest/reference/index.html).

Back to top

## Check the AWS Region your AWS CLI command is using

<a name="general-region"></a>

Note
You must specify an AWS Region when using the AWS CLI, either explicitly or by setting a default Region. For a list of all of the AWS Regions that you can specify, see [AWS Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html) in the *Amazon Web Services General Reference*. The AWS Region designators used by the AWS CLI are the same names that you see in AWS Management Console URLs and service endpoints.

Errors or unexpected results might occur if an AWS service isn't available for your specified AWS Region or your resources are located in a different AWS Region. In order of precedence, the AWS Region is set in the following ways:
+ The --region command line option.
+ The SDK compatible AWS\_REGION environment variable.
+ The AWS\_DEFAULT\_REGION environment variable.
+ The [region](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md) profile setting.

Confirm you're using the correct AWS Region for your resources.

Back to top
