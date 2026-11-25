---
title: "Systems Manager examples using AWS CLI: put-parameter"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Systems Manager examples using AWS CLI: put-parameter."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-67.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ssm-code-examples-69.md
---

# Systems Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ssm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Systems Manager examples using AWS CLI: put-parameter.

## put-parameter

<a name="ssm_PutParameter_cli_topic"></a>

The following code example shows how to use put-parameter.

AWS CLI
Example 1: To change a parameter value
The following put-parameter example changes the value of the specified parameter.

```
aws ssm put-parameter \
    --name {{"MyStringParameter"}} \
    --type {{"String"}} \
    --value {{"Vici"}} \
    --overwrite
```
Output:

```
{
    "Version": 2,
    "Tier": "Standard"
}
```
For more information, see [Create a Systems Manager parameter (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/param-create-cli.html), [Managing parameter tiers](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-advanced-parameters.html), and [Working with parameter policies](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-policies.html) in the *AWS Systems Manager User Guide*.
Example 2: To create an advanced parameter
The following put-parameter example creates an advanced parameter.

```
aws ssm put-parameter \
    --name {{"MyAdvancedParameter"}} \
    --description {{"This is an advanced parameter"}} \
    --value {{"Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat [truncated]"}} \
    --type {{"String"}} \
    --tier {{Advanced}}
```
Output:

## put-parameter (cont. 1)

```
{
    "Version": 1,
    "Tier": "Advanced"
}
```
For more information, see [Create a Systems Manager parameter (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/param-create-cli.html), [Managing parameter tiers](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-advanced-parameters.html), and [Working with parameter policies](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-policies.html) in the *AWS Systems Manager User Guide*.
Example 3: To convert a standard parameter to an advanced parameter
The following put-parameter example converts an existing standard parameter into an advanced parameter.

```
aws ssm put-parameter \
    --name {{"MyConvertedParameter"}} \
    --value {{"abc123"}} \
    --type {{"String"}} \
    --tier {{Advanced}} \
    --overwrite
```
Output:

```
{
    "Version": 2,
    "Tier": "Advanced"
}
```
For more information, see [Create a Systems Manager parameter (AWS CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/param-create-cli.html), [Managing parameter tiers](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-advanced-parameters.html), and [Working with parameter policies](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-policies.html) in the *AWS Systems Manager User Guide*.
Example 4: To create a parameter with a policy attached
The following put-parameter example creates an advanced parameter with a parameter policy attached.
