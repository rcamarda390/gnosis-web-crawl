---
title: "MemoryDB examples using AWS CLI: describe-parameter-groups"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MemoryDB examples using AWS CLI: describe-parameter-groups."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-8.md
---

# MemoryDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MemoryDB examples using AWS CLI: describe-parameter-groups.

## describe-parameter-groups

<a name="memorydb_DescribeParameterGroups_cli_topic"></a>

The following code example shows how to use describe-parameter-groups.

AWS CLI
To return a list of parameter groups
The following describe-parameter-groups example returns a list of parameter groups.

```
aws memorydb describe-parameter-groups
```
Output:

```
{
    "ParameterGroups": [
        {
            "Name": "default.memorydb-redis6",
            "Family": "memorydb_redis6",
            "Description": "Default parameter group for memorydb_redis6",
            "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:parametergroup/default.memorydb-redis6"
        }
    ]
}
```
For more information, see [Configuring engine parameters using parameter groups](https://docs.aws.amazon.com/memorydb/latest/devguide/parametergroups.html) in the *MemoryDB User Guide*.
+  For API details, see [DescribeParameterGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/describe-parameter-groups.html) in *AWS CLI Command Reference*.

## describe-parameters

<a name="memorydb_DescribeParameters_cli_topic"></a>

The following code example shows how to use describe-parameters.

AWS CLI
To return a list of parameters
The following describe-parameters example returns a list of parameters.

```
aws memorydb describe-parameters \
    --parameter-group-name {{default.memorydb-redis6}}
```
Output:
