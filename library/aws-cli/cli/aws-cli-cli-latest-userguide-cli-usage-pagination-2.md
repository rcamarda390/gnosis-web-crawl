---
title: "Using the pagination options in the AWS CLI: How to use the --starting-token parameter"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-pagination.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using the pagination options in the AWS CLI: How to use the --starting-token parameter."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-pagination.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-pagination-3.md
---

# Using the pagination options in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-pagination.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using the pagination options in the AWS CLI: How to use the --starting-token parameter.

## How to use the --starting-token parameter

<a name="cli-usage-pagination-startingtoken"></a>

If the number of items output (--max-items) is fewer than the total number of items returned by the underlying API calls, the output includes a NextToken that you can pass to a subsequent command to retrieve the next set of items. The following example shows how to use the NextToken value returned by the previous example, and enables you to retrieve the second 100 items.

Note
The parameter --starting-token cannot be null or empty. If the previous command does not return a NextToken value, there are no more items to return and you do not need to call the command again.

```
$ aws s3api list-objects \
    --bucket amzn-s3-demo-bucket \
    --max-items 100 \
    {{--starting-token eyJNYXJrZXIiOiBudWxsLCAiYm90b190cnVuY2F0ZV9hbW91bnQiOiAxfQ==}}
{
    "Contents": [
...
```

The specified AWS service might not return items in the same order each time you call. If you specify different values for --page-size and --max-items, you can get unexpected results with missing or duplicated items. To prevent this, use the same number for --page-size and --max-items to sync the AWS CLI pagination with the pagination of the underlying service. You can also retrieve the whole list and perform any necessary paging operations locally.

## Client-side pager

<a name="cli-usage-pagination-clientside"></a>

AWS CLI version 2 provides the use of a client-side pager program for output. By default, this feature returns all output through your operating system’s default pager program.

In order of precedence, you can specify the output pager in the following ways:
+ Using the cli_pager setting in the config file in the default or named profile.
+ Using the AWS_PAGER environment variable.
+ Using the PAGER environment variable.

In order of precedence, you can disable all use of an external paging program in the following ways:
+ Use the --no-cli-pager command line option to disable the pager for a single command use.
+ Set the cli_pager setting or AWS_PAGER variable to an empty string.

Topics
+ cli\_pager
+ AWS\_PAGER
+ --no-cli-pager
+ Pager flags

## How to use the cli\_pager setting

<a name="cli-usage-pagination-clipager"></a>

You can save your frequently used configuration settings and credentials in files that are maintained by the AWS CLI. Settings in a name profile take precedence over settings in the default profile. For more information on configuration settings, see [Configuration and credential file settings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).

The following example sets the default output pager to the less program.

```
[default]
cli_pager=less
```

The following example sets the default to disable the use of a pager.

```
[default]
cli_pager=
```

## How to set the AWS\_PAGER environment variable

<a name="cli-usage-pagination-awspager"></a>

The following example sets the default output pager to the less program. For more information on environment variables, see [Configuring environment variables for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-envvars.md).

#### [ Linux and macOS ]

```
$ export AWS_PAGER="less"
```

#### [ Windows ]

```
C:\> setx AWS_PAGER "less"
```

## How to use the --no-cli-pager option

<a name="cli-usage-pagination-noclipager"></a>

To disable the use of a pager on a single command, use the --no-cli-pager option. For more information on command line options, see [Command line options in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options.md).

```
$ aws s3api list-objects \
    --bucket amzn-s3-demo-bucket \
    {{--no-cli-pager}}
{
    "Contents": [
...
```
