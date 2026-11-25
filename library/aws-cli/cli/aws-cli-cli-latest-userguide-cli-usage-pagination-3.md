---
title: "Using the pagination options in the AWS CLI: How to use pager flags"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-pagination.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using the pagination options in the AWS CLI: How to use pager flags."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-pagination.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-pagination-2.md
---

# Using the pagination options in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-pagination.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using the pagination options in the AWS CLI: How to use pager flags.

## How to use pager flags

<a name="cli-usage-pagination-flags"></a>

You can specify flags to use automatically with your paging program. Flags are dependent on the paging program you use. The below examples are for the typical defaults of less and more.

#### [ Linux and macOS ]

If you do not specify otherwise, the pager AWS CLI version 2 uses by default is less. If you don't have the LESS environment variable set, the AWS CLI version 2 uses the FRX flags. You can combine flags by specifying them when setting the AWS CLI pager.

The following example uses the S flag. This flag then combines with the default FRX flags to create a final FRXS flag.

```
$ export AWS_PAGER="less -S"
```

If you don't want any of the FRX flags, you can negate them. The following example negates the F flag to create a final RX flag.

```
$ export AWS_PAGER="less -+F"
```

For more information on less flags see [less](http://manpages.org/less/1#options) on *manpages.org*.

#### [ Windows ]

If you do not specify otherwise, the pager AWS CLI version 2 uses by default is more with no additional flags.

The following example uses the /c parameter.

```
C:\> setx AWS_PAGER "more /c"
```

For more information on more flags, see [more](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/more) on *Microsoft Docs*.
