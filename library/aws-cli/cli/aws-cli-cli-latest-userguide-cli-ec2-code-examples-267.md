---
title: "Amazon EC2 examples using AWS CLI: modify-instance-metadata-options (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-instance-metadata-options (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-266.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-268.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-instance-metadata-options (cont. 1).

## modify-instance-metadata-options (cont. 1)

```
aws ec2 modify-instance-metadata-options \
    --instance-id {{i-1234567898abcdef0}} \
    --http-protocol-ipv6 {{enabled}} \
    --http-endpoint {{enabled}}
```
Output:

```
{
    "InstanceId": "i-1234567898abcdef0",
    "InstanceMetadataOptions": {
        "State": "pending",
        "HttpTokens": "required",
        "HttpPutResponseHopLimit": 1,
        "HttpEndpoint": "enabled",
        "HttpProtocolIpv6": "enabled"
    }
}
```
For more information, see [Instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyInstanceMetadataOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-instance-metadata-options.html) in *AWS CLI Command Reference*.

## modify-instance-placement

<a name="ec2_ModifyInstancePlacement_cli_topic"></a>

The following code example shows how to use modify-instance-placement.

AWS CLI
Example 1: To remove an instance's affinity with a Dedicated Host
The following modify-instance-placement example removes an instance's affinity with a Dedicated Host and enables it to launch on any available Dedicated Host in your account that supports its instance type.

```
aws ec2 modify-instance-placement \
    --instance-id {{i-0e6ddf6187EXAMPLE}} \
    --affinity {{default}}
```
Output:

```
{
    "Return": true
}
```
Example 2: To establish affinity between an instance and the specified Dedicated Host
The following modify-instance-placement example establishes a launch relationship between an instance and a Dedicated Host. The instance is only able to run on the specified Dedicated Host.

```
aws ec2 modify-instance-placement \
    --instance-id {{i-0e6ddf6187EXAMPLE}} \
    --affinity {{host}} \
    --host-id {{i-0e6ddf6187EXAMPLE}}
```
Output:

```
{
    "Return": true
}
```
Example 3: To move an instance to a placement group
The following modify-instance-placement example moves an instance to a placement group by stopping the instance, modifying the instance placement, and then restarting the instance.
Stop the instance.

```
aws ec2 stop-instances \
    --instance-ids {{i-1234567890abcdef0}}
```
Modify the placement.

```
aws ec2 modify-instance-placement \
    --instance-id {{i-1234567890abcdef0}} \
    --group-name {{MySpreadGroup}}
```
Output:

```
{
    "Return": true
}
```
Restart the instance.

## modify-instance-placement (cont. 1)

```
aws ec2 start-instances \
    --instance-ids {{i-1234567890abcdef0}}
```
Example 4: To remove an instance from a placement group
The following modify-instance-placement example removes an instance from a placement group by stopping the instance, modifying the instance placement, and then restarting the instance. The following example specifies an empty string ("") for the placement group name to indicate that the instance is not to be located in a placement group.
Stop the instance.

```
aws ec2 stop-instances \
    --instance-ids {{i-1234567890abcdef0}}
```
Modify the placement (Windows Command Prompt).

```
aws ec2 modify-instance-placement \
    --instance-id {{i-1234567890abcdef0}} \
    --group-name ""
```
Modify the placement (Windows PowerShell, Linux, and macOS).

```
aws ec2 modify-instance-placement {{`}}
    --instance-id {{i-1234567890abcdef0}} {{`}}
    --group-name ''
```
Output:

```
{
    "Return": true
}
```
Restart the instance.

```
aws ec2 start-instances \
    --instance-ids {{i-1234567890abcdef0}}
```
For more information, see [Modify Dedicated Host tenancy and affinity](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/moving-instances-dedicated-hosts.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyInstancePlacement](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-instance-placement.html) in *AWS CLI Command Reference*.
