---
title: "Using quotation marks and literals with strings in the AWS CLI: Using quotation marks inside strings (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using quotation marks and literals with strings in the AWS CLI: Using quotation marks inside strings (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings-2.md
---

# Using quotation marks and literals with strings in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using quotation marks and literals with strings in the AWS CLI: Using quotation marks inside strings (cont. 3).

## Using quotation marks inside strings (cont. 3)

```
PS C:\> aws ec2 run-instances `
    --image-id ami-12345678 `
    --block-device-mappings {{"}}[{{{`\"}}DeviceName{{`\"}}:{{`\"}}/dev/sdb{{`\"}},{{`\"}}Ebs{{`\"}}:{{{`\"}}VolumeSize{{`\"}}:20,{{`\"}}DeleteOnTermination{{`\"}}:false,{{`\"}}VolumeType{{`\"}}:{{`\"}}standard{{`\"}}}}]{{"}}
```
Blobs (recommended)
To bypass PowerShell quoting rules for JSON data input, use Blobs to pass your JSON data directly to the AWS CLI. For more information on Blobs, see [Blob](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-types.md).

#### [ Windows command prompt ]

The Windows command prompt requires double quotation marks " " to enclose the JSON data structure. Also, to prevent the command processor from misinterpreting the double quotation marks embedded in the JSON, you must also escape (precede with a backslash \ character) each double quotation mark " within the JSON data structure itself, as in the following example.

```
C:\> aws ec2 run-instances ^
    --image-id ami-12345678 ^
    --block-device-mappings {{"}}[{{{\"}}DeviceName{{\"}}:{{\"}}/dev/sdb{{\"}},{{\"}}Ebs{{\"}}:{{{\"}}VolumeSize{{\"}}:20,{{\"}}DeleteOnTermination{{\"}}:false,{{\"}}VolumeType{{\"}}:{{\"}}standard{{\"}}}}]{{"}}
```

Only the outermost double quotation marks are not escaped.
