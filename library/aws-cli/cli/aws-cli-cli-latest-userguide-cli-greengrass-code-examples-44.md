---
title: "AWS IoT Greengrass examples using AWS CLI: update-connectivity-info"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Greengrass examples using AWS CLI: update-connectivity-info."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-43.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-45.md
---

# AWS IoT Greengrass examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Greengrass examples using AWS CLI: update-connectivity-info.

## update-connectivity-info

<a name="greengrass_UpdateConnectivityInfo_cli_topic"></a>

The following code example shows how to use update-connectivity-info.

AWS CLI
To update the connectivity information for a Greengrass core
The following update-connectivity-info example changes the endpoints that devices can use to connect to the specified Greengrass core. Connectivity information is a list of IP addresses or domain names, with corresponding port numbers and optional customer-defined metadata. You might need to update connectivity information when the local network changes.

```
aws greengrass update-connectivity-info \
    --thing-name {{"MyGroup_Core"}} \
    --connectivity-info "[{\"Metadata\":\"\",\"PortNumber\":8883,\"HostAddress\":\"127.0.0.1\",\"Id\":\"localhost_127.0.0.1_0\"},{\"Metadata\":\"\",\"PortNumber\":8883,\"HostAddress\":\"192.168.1.3\",\"Id\":\"localIP_192.168.1.3\"}]"
```
Output:

```
{
    "Version": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Configure the MQTT port for local messaging](https://docs.aws.amazon.com/greengrass/v1/developerguide/gg-core.html#config-local-mqtt-port) in the *AWS IoT Greengrass Version 1 Developer Guide*.
+  For API details, see [UpdateConnectivityInfo](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/update-connectivity-info.html) in *AWS CLI Command Reference*.

## update-connector-definition

<a name="greengrass_UpdateConnectorDefinition_cli_topic"></a>

The following code example shows how to use update-connector-definition.

AWS CLI
To update the name for a connector definition
The following update-connector-definition example updates the name for the specified connector definition. If you want to update the details for the connector, use the create-connector-definition-version command to create a new version.

```
aws greengrass update-connector-definition \
    --connector-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --name {{"GreengrassConnectors2019"}}
```
This command produces no output.
For more information, see [Integrate with services and protocols using Greengrass connectors](https://docs.aws.amazon.com/greengrass/v1/developerguide/connectors.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [UpdateConnectorDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/update-connector-definition.html) in *AWS CLI Command Reference*.

## update-core-definition

<a name="greengrass_UpdateCoreDefinition_cli_topic"></a>

The following code example shows how to use update-core-definition.

AWS CLI
To update a core definition
The following update-core-definition example changes the name of the specified core definition. You can update only the name property of a core definition.

```
aws greengrass update-core-definition \
    --core-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}} \
    --name {{"MyCoreDevices"}}
```
This command produces no output.
For more information, see [Configure the AWS IoT Greengrass core](https://docs.aws.amazon.com/greengrass/v1/developerguide/gg-core.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [UpdateCoreDefinition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/update-core-definition.html) in *AWS CLI Command Reference*.
