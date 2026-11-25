---
title: "AWS IoT Greengrass examples using AWS CLI: create-deployment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Greengrass examples using AWS CLI: create-deployment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-7.md
---

# AWS IoT Greengrass examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Greengrass examples using AWS CLI: create-deployment.

## create-deployment

<a name="greengrass_CreateDeployment_cli_topic"></a>

The following code example shows how to use create-deployment.

AWS CLI
To create a deployment for a version of a Greengrass group
The following create-deployment example deploys the specified version of a Greengrass group.

```
aws greengrass create-deployment \
    --deployment-type {{NewDeployment}} \
    --group-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --group-version-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"}}
```
Output:

```
{
    "DeploymentArn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/groups/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/deployments/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "DeploymentId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
}
```
For more information, see [Getting started with Greengrass connectors (CLI)](https://docs.aws.amazon.com/greengrass/v1/developerguide/connectors-cli.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [CreateDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/create-deployment.html) in *AWS CLI Command Reference*.

## create-device-definition-version

<a name="greengrass_CreateDeviceDefinitionVersion_cli_topic"></a>

The following code example shows how to use create-device-definition-version.

AWS CLI
To create a device definition version
The following create-device-definition-version example creates a device definition version and associates it with the specified device definition. The version defines two devices. Before you can create a Greengrass device, you must first create and provision the corresponding AWS IoT thing. This process includes the following iot commands that you must run to get the required information for the Greengrass command:
Create the AWS IoT thing that corresponds to the device.

```
aws iot create-thing \
    --thing-name "InteriorTherm"
```
Output:

```
{
    "thingArn": "arn:aws:iot:us-west-2:123456789012:thing/InteriorTherm",
    "thingName": "InteriorTherm",
    "thingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
Create public and private keys and the device certificate for the thing. This example uses the create-keys-and-certificate command and requires write permissions to the current directory. Alternatively, you can use the create-certificate-from-csr command.

```
aws iot create-keys-and-certificate \
    --set-as-active \
    --certificate-pem-outfile "myDevice.cert.pem" \
    --public-key-outfile "myDevice.public.key" \
    --private-key-outfile "myDevice.private.key"
```
Output:
