---
title: "Enabling and using command prompts in the AWS CLI: Auto-prompt features (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-prompting.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Enabling and using command prompts in the AWS CLI: Auto-prompt features (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-prompting.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-prompting-3.md
---

# Enabling and using command prompts in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-prompting.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Enabling and using command prompts in the AWS CLI: Auto-prompt features (cont. 1).

## Auto-prompt features (cont. 1)

Resource completion
The auto-prompt makes AWS API calls using available AWS resource properties to suggest resource values. This allows for auto-prompt to suggest possible resources you own when entering in parameters. In the following example auto-prompt lists your table names when filling in the --table-name parameter for the aws dynamodb describe-table command.

```
$ aws dynamodb describe-table
> aws dynamodb describe-table {{--table-name }}
                                            Table1
                                            Table2
                                            Table3
```

Shorthand completion
For parameters that use shorthand syntax, auto-prompt suggests values to use. In the following example, auto-prompt lists shorthand syntax values for the --placement parameter in the aws ec2 run-instances command.

```
$ aws ec2 run-instances
> aws ec2 run-instances {{--placement }}
 AvailabilityZone=      [string] The Availability Zone of the instance. If not specified, an Availability Zone wil...
 Affinity=              [string] The affinity setting for the instance on the Dedicated Host. This parameter is no...
 GroupName=             [string] The name of the placement group the instance is in.
 PartitionNumber=       [integer] The number of the partition the instance is in. Valid only if the placement grou...
```

File completion
When filling out parameters in aws commands, auto-complete suggests local filenames after using the prefix file:// or fileb://. In the following example, auto-prompt suggests local files after entering in --item file:// for the aws ec2 run-instances command.

```
$ aws ec2 run-instances
> aws ec2 run-instances {{--item file:// }}
                         item1.txt
                         file1.json
                         file2.json
```

## Auto-prompt features (cont. 2)

Region completion
When using the global parameter --region, auto-prompt lists possible Regions to select from. In the following example, auto-prompt suggests Regions in alphabetical order after entering in --region for the aws dynamodb list-tables command.

```
$ aws dynamodb list-tables
> aws dynamodb list-tables {{--region }}
                                     af-south-1
                                     ap-east-1
                                     ap-northeast-1
                                     ap-northeast-2
```

Profile completion
When using the global parameter --profile, auto-prompt lists your profiles. In the following example, auto-prompt suggests your profiles after entering in --profile for the aws dynamodb list-tables command.

```
$ aws dynamodb list-tables
> aws dynamodb list-tables {{--profile }}
                                     profile1
                                     profile2
                                     profile3
```

Fuzzy searching
Complete commands and values that contain a specific set of characters. In the following example, auto-prompt suggests Regions that contain eu after entering in --region eu for the aws dynamodb list-tables command.

```
$ aws dynamodb list-tables
> aws dynamodb list-tables {{--region west}}
                                         eu-west-1
                                         eu-west-2
                                         eu-west-3
                                         us-west-1
```

History
To view and run previously used commands in auto-prompt mode, press CTRL \+ R. History lists previous commands that you can select by using the arrow keys. In the following example, the auto-prompt mode history is displayed.

```
$ aws
> aws
        dynamodb list-tables
        s3 ls
```
