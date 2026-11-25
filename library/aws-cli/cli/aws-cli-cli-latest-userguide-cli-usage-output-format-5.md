---
title: "Setting the output format in the AWS CLI: Text output format (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-output-format.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Setting the output format in the AWS CLI: Text output format (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output-format-6.md
---

# Setting the output format in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-output-format.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setting the output format in the AWS CLI: Text output format (cont. 3).

## Text output format (cont. 3)

```NONE
-4b41a37c
i-a071c394
i-3045b007
i-6fc67758
```

Notice that although the previous example does show how to use the --query parameter to parse the underlying JSON objects and pull out the desired column, PowerShell has its own ability to handle JSON, if cross-platform compatibility isn't a concern. Instead of handling the output as text, as most command shells require, PowerShell lets you use the ConvertFrom-JSON cmdlet to produce a hierarchically structured object. You can then directly access the member you want from that object.

```CS
(aws ec2 describe-instances --output json | ConvertFrom-Json).Reservations.Instances.InstanceId
```

Tip
If you output text, and filter the output to a single field using the --query parameter, the output is a single line of tab-separated values. To get each value onto a separate line, you can put the output field in brackets, as shown in the following examples.
Tab separated, single-line output:

```BASH
$ aws iam list-groups-for-user --user-name susan  --output text --query "Groups[].GroupName"
```

```NONE
HRDepartment    Developers      SpreadsheetUsers  LocalAdmins
```
Each value on its own line by putting [GroupName] in brackets:

```BASH
$ aws iam list-groups-for-user --user-name susan  --output text --query "Groups[].{{[}}GroupName{{]}}"
```

```NONE
HRDepartment
Developers
SpreadsheetUsers
LocalAdmins
```

## Table output format

<a name="table-output"></a>

The table format produces human-readable representations of complex AWS CLI output in a tabular form.

```BASH
$ aws iam list-users --output table
```

```NONE
-----------------------------------------------------------------------------------------------------------------------------------------------------------------
|                                                                                 ListUsers                                                                     |
+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
||                                                                                  Users                                                                      ||
|+----------------------------------------------------+---------------------------+---------------------------+----------+-----------------------+-------------+|
||                         Arn                        |       CreateDate          |    PasswordLastUsed       |   Path   |        UserId         |   UserName  ||
|+----------------------------------------------------+---------------------------+---------------------------+----------+-----------------------+-------------+|
||  arn:aws:iam::123456789012:user/Admin              | 2014-10-16T16:03:09+00:00 | 2016-06-03T18:37:29+00:00 | /        | AIDA1111111111EXAMPLE | Admin       ||
||  arn:aws:iam::123456789012:user/backup/backup-user | 2019-09-17T19:30:40+00:00 |                           | /backup/ | AIDA2222222222EXAMPLE | backup-user ||
||  arn:aws:iam::123456789012:user/cli-user           | 2019-09-17T19:11:39+00:00 |                           | /        | AIDA3333333333EXAMPLE | cli-user    ||
+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
```
