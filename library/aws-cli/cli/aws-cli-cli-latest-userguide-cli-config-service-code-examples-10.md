---
title: "AWS Config examples using AWS CLI: put-configuration-recorder"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Config examples using AWS CLI: put-configuration-recorder."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-11.md
---

# AWS Config examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Config examples using AWS CLI: put-configuration-recorder.

## put-configuration-recorder

<a name="config-service_PutConfigurationRecorder_cli_topic"></a>

The following code example shows how to use put-configuration-recorder.

AWS CLI
Example 1: To record all supported resources
The following put-configuration-recorder example creates a configuration recorder that tracks changes to all supported resource types, including global resource types.

```
aws configservice put-configuration-recorder \
    --configuration-recorder {{name=default,roleARN=arn:aws:iam::123456789012:role/config-role}} \
    --recording-group {{allSupported=true,includeGlobalResourceTypes=true}}
```
This command produces no output. To verify the settings of your configuration recorder, run the describe-configuration-recorders command.
For more information, see [Recording AWS Resources with AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html) in the *AWS Config Developer Guide*.
Example 2: To record specific types of resources
The following put-configuration-recorder example creates a configuration recorder that tracks changes to only those types of resources that are specified in the JSON file for the --recording-group option.

```
aws configservice put-configuration-recorder \
    --configuration-recorder {{name=default,roleARN=arn:aws:iam::123456789012:role/config-role}} \
    --recording-group {{file://recordingGroup.json}}
```
recordingGroup.json is a JSON file that specifies the types of resources that AWS Config will record.
Contents of recordingGroup.json:

## put-configuration-recorder (cont. 1)

```
{
    "allSupported": false,
    "includeGlobalResourceTypes": false,
    "resourceTypes": [
        "AWS::EC2::EIP",
        "AWS::EC2::Instance",
        "AWS::EC2::NetworkAcl",
        "AWS::EC2::SecurityGroup",
        "AWS::CloudTrail::Trail",
        "AWS::EC2::Volume",
        "AWS::EC2::VPC",
        "AWS::IAM::User",
        "AWS::IAM::Policy"
    ]
}
```
Before you can specify resource types for the resourceTypes key, you must set the allSupported and includeGlobalResourceTypes options to false or omit them.
This command produces no output. To verify the settings of your configuration recorder, run the describe-configuration-recorders command.
For more information, see [Recording AWS Resources with AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/select-resources.html) in the *AWS Config Developer Guide*.
Example 3: To select all supported resources excluding specific types of resources
The following put-configuration-recorder example creates a configuration recorder that tracks changes to all current and future supported resource types excluding those types of resources that are specified in the JSON file for the --recording-group option.

```
aws configservice put-configuration-recorder \
    --configuration-recorder {{name=default,roleARN=arn:aws:iam::123456789012:role/config-role}} \
    --recording-group {{file://recordingGroup.json}}
```
recordingGroup.json is a JSON file that specifies the types of resources that AWS Config will record.
Contents of recordingGroup.json:
