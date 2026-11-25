---
title: "Command structure in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-commandstructure.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Command structure in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-commandstructure-2.md
---

# Command structure in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-commandstructure.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Command structure in the AWS CLI.

This topic covers how AWS Command Line Interface (AWS CLI) command is structured, and how to use wait commands.

Topics
+ Command structure
+ Wait commands

## Command structure

<a name="cli-usage-commandstructure-structure.title"></a>

The AWS CLI uses a multipart structure on the command line that must be specified in this order:

1. The base call to the aws program.

1. The top-level *command*, which typically corresponds to an AWS service supported by the AWS CLI.

1. The *subcommand* that specifies which operation to perform.

1. General AWS CLI options or parameters required by the operation. You can specify these in any order as long as they follow the first three parts. If an exclusive parameter is specified multiple times, only the *last value* applies.

```
$ aws <{{command}}> <{{subcommand}}> [{{options and parameters}}]
```

Parameters can take various types of input values, such as numbers, strings, lists, maps, and JSON structures. What is supported is dependent upon the command and subcommand you specify.

### Examples
<a name="cli-usage-commandstructure-structure-example"></a>

Amazon S3

The following example lists all of your Amazon S3 buckets.

```
$ aws s3 ls
2018-12-11 17:08:50 amzn-s3-demo-bucket1
2018-12-14 14:55:44 amzn-s3-demo-bucket2
```

For more information on the Amazon S3 commands, see [aws s3](https://docs.aws.amazon.com/cli/latest/reference/s3/index.html) in the *AWS CLI Command Reference*.

AWS CloudFormation

The following [create-change-set](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-change-set.html)command example changes the cloudformation stack name to {{my-change-set}}.

```
$ aws cloudformation create-change-set --stack-name {{my-stack}} --change-set-name {{my-change-set}}
```

For more information on the AWS CloudFormation commands, see [aws cloudformation](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/index.html) in the *AWS CLI Command Reference*.

## Wait commands

<a name="cli-usage-commandstructure-wait"></a>

Some AWS services have wait commands available. Any command that uses aws wait usually waits until a command is complete before it moves on to the next step. This is especially useful for multipart commands or scripting, as you can use a wait command to prevent moving to subsequent steps if the wait command fails.

The AWS CLI uses a multipart structure on the command line for the wait command that must be specified in this order:

1. The base call to the aws program.

1. The top-level *command*, which typically corresponds to an AWS service supported by the AWS CLI.

1. The wait command.

1. The *subcommand* that specifies which operation to perform.

1. General CLI options or parameters required by the operation. You can specify these in any order as long as they follow the first three parts. If an exclusive parameter is specified multiple times, only the *last value* applies.

```
$ aws <{{command}}> wait <{{subcommand}}> [{{options and parameters}}]
```

Parameters can take various types of input values, such as numbers, strings, lists, maps, and JSON structures. What is supported is dependent upon the command and subcommand you specify.

Note
Not every AWS service supports wait commands. See the [AWS CLI version 2 reference guide](https://docs.aws.amazon.com/cli/latest/reference/index.html) to see if your service supports wait commands.
