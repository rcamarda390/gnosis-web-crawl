---
title: "Device Farm examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_device-farm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Device Farm examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-device-farm-code-examples-2.md
---

# Device Farm examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_device-farm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Device Farm examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Device Farm.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-device-pool

<a name="device-farm_CreateDevicePool_cli_topic"></a>

The following code example shows how to use create-device-pool.

AWS CLI
To create a device pool
The following create-device-pool example creates an Android device pool for a project.

```
aws devicefarm create-device-pool \
    --name {{pool1}} \
    --rules {{file://device-pool-rules.json}} \
    --project-arn {{"arn:aws:devicefarm:us-west-2:123456789012:project:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
You can get the project ARN from the output of create-project or list-projects. The file device-pool-rules.json is a JSON document in the current folder that specifies the device platform.
Contents of device-pool-rules.json:

```
[
    {
        "attribute": "PLATFORM",
        "operator": "EQUALS",
        "value": "\"ANDROID\""
    }
]
```
Output:

```
{
    "devicePool": {
        "rules": [
            {
                "operator": "EQUALS",
                "attribute": "PLATFORM",
                "value": "\"ANDROID\""
            }
        ],
        "type": "PRIVATE",
        "name": "pool1",
        "arn": "arn:aws:devicefarm:us-west-2:123456789012:devicepool:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
    }
}
```
For more information, see [Creating a device pool in AWS Device Farm](https://docs.aws.amazon.com/devicefarm/latest/developerguide/how-to-create-device-pool.html) in the *AWS Device Farm Developer Guide*.
+  For API details, see [CreateDevicePool](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/devicefarm/create-device-pool.html) in *AWS CLI Command Reference*.

## create-project

<a name="device-farm_CreateProject_cli_topic"></a>

The following code example shows how to use create-project.

AWS CLI
To create a project
The following create-project example creates a new project named my-project.

```
aws devicefarm create-project \
    --name {{my-project}}
```
Output:

```
{
    "project": {
        "name": "myproject",
        "arn": "arn:aws:devicefarm:us-west-2:123456789012:project:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "created": 1503612890.057
    }
}
```
For more information, see [Creating a project in AWS Device Farm](https://docs.aws.amazon.com/devicefarm/latest/developerguide/how-to-create-project.html) in the *AWS Device Farm Developer Guide*.
+  For API details, see [CreateProject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/devicefarm/create-project.html) in *AWS CLI Command Reference*.
