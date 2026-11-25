---
title: "Command line options in the AWS CLI: AWS CLI supported global command line options (cont. 5)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Command line options in the AWS CLI: AWS CLI supported global command line options (cont. 5)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-options-3.md
---

# Command line options in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Command line options in the AWS CLI: AWS CLI supported global command line options (cont. 5).

## AWS CLI supported global command line options (cont. 5)

--profile 
Specifies the [named profile](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md) to use for this command. To set up additional named profiles, you can use the aws configure command with the --profile option.

```
$ aws configure --profile {{<profilename>}}
```

--query 
Specifies a [JMESPath query](https://jmespath.org/) to use in filtering the response data. For more information, see [Filtering output in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-filter.md).

--region 
Specifies which AWS Region to send this command's AWS request to. For a list of all of the Regions that you can specify, see [AWS Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html) in the *Amazon Web Services General Reference*.

--version
A Boolean switch that displays the current version of the AWS CLI program that is running.

## Common uses of command line options

<a name="cli-configure-options-common"></a>

Common uses for command line options include checking your resources in multiple AWS Regions, and changing the output format for legibility or ease of use when scripting. In the following examples, we run the describe-instances command against each Region until we find which Region our instance is in.

```
$ aws ec2 describe-instances --output table --region {{us-west-1}}
-------------------
|DescribeInstances|
+-----------------+
$ aws ec2 describe-instances --output table --region {{us-west-2}}
------------------------------------------------------------------------------
|                              DescribeInstances                             |
+----------------------------------------------------------------------------+
||                               Reservations                               ||
|+-------------------------------------+------------------------------------+|
||  OwnerId                            |  012345678901                      ||
||  ReservationId                      |  r-abcdefgh                        ||
|+-------------------------------------+------------------------------------+|
|||                                Instances                               |||
||+------------------------+-----------------------------------------------+||
|||  AmiLaunchIndex        |  0                                            |||
|||  Architecture          |  x86_64                                       |||
...
```
