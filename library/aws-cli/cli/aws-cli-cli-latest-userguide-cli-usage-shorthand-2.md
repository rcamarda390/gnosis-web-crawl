---
title: "Using shorthand syntax in the AWS CLI: Using shorthand syntax with the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-shorthand.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using shorthand syntax in the AWS CLI: Using shorthand syntax with the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-shorthand.md
---

# Using shorthand syntax in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-shorthand.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using shorthand syntax in the AWS CLI: Using shorthand syntax with the AWS CLI.

## Using shorthand syntax with the AWS CLI

<a name="shorthand-list-parameters"></a>

You can specify Input parameters in a list form in two ways: JSON or shorthand. The AWS CLI shorthand syntax is designed to make it easier to pass in lists with number, string, or non-nested structures.

The basic format is shown here, where values in the list are separated by a single space.

```
--option {{value1 value2 value3}}
```

This is equivalent to the following example, formatted in JSON.

```
--option {{'[value1,value2,value3]'}}
```

As previously mentioned, you can specify a list of numbers, a list of strings, or a list of non-nested structures in shorthand. The following is an example of the stop-instances command for Amazon Elastic Compute Cloud (Amazon EC2), where the input parameter (list of strings) for the --instance-ids option is specified in shorthand.

```
$ aws ec2 stop-instances \
    --instance-ids {{i-1486157a i-1286157c i-ec3a7e87}}
```

This is equivalent to the following example formatted in JSON.

```
$ aws ec2 stop-instances \
    --instance-ids {{'["i-1486157a","i-1286157c","i-ec3a7e87"]'}}
```

The following example shows the Amazon EC2 create-tags command, which takes a list of non-nested structures for the --tags option. The --resources option specifies the ID of the instance to tag.

```
$ aws ec2 create-tags \
    --resources i-1286157c \
    --tags {{Key=My1stTag,Value=Value1 Key=My2ndTag,Value=Value2 Key=My3rdTag,Value=Value3}}
```

This is equivalent to the following example, formatted in JSON. The JSON parameter is written over multiple lines for readability.

```
$ aws ec2 create-tags \
    --resources i-1286157c \
    --tags {{'[
        {"Key": "My1stTag", "Value": "Value1"},
        {"Key": "My2ndTag", "Value": "Value2"},
        {"Key": "My3rdTag", "Value": "Value3"}
    ]'}}
```
