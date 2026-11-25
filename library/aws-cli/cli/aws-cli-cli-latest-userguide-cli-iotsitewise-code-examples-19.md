---
title: "AWS IoT SiteWise examples using AWS CLI: update-gateway-capability-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI: update-gateway-capability-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-20.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI: update-gateway-capability-configuration.

## update-gateway-capability-configuration

<a name="iotsitewise_UpdateGatewayCapabilityConfiguration_cli_topic"></a>

The following code example shows how to use update-gateway-capability-configuration.

AWS CLI
To update a gateway capability
The following update-gateway-capability-configuration example configures an OPC-UA source with the following properties:
Trusts any certificate.Uses the Basic256 algorithm to secure messages.Uses the SignAndEncrypt mode to secure connections.Uses authentication credentials stored in an AWS Secrets Manager secret.
The capability configuration is in the opc-ua-capability-configuration.json file.

```
aws iotsitewise update-gateway-capability-configuration \
    --gateway-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --capability-namespace {{"iotsitewise:opcuacollector:1"}} \
    --capability-configuration {{file://opc-ua-capability-configuration.json}}
```
Contents of opc-ua-capability-configuration.json:

```
{
    "sources": [
        {
            "name": "Wind Farm #1",
            "endpoint": {
                "certificateTrust": {
                    "type": "TrustAny"
                },
                "endpointUri": "opc.tcp://203.0.113.0:49320",
                "securityPolicy": "BASIC256",
                "messageSecurityMode": "SIGN_AND_ENCRYPT",
                "identityProvider": {
                    "type": "Username",
                    "usernameSecretArn": "arn:aws:secretsmanager:us-west-2:123456789012:secret:greengrass-windfarm1-auth-1ABCDE"
                },
                "nodeFilterRules": []
            },
            "measurementDataStreamPrefix": ""
        }
    ]
}
```
Output:

## update-gateway-capability-configuration (cont. 1)

```
{
    "capabilityNamespace": "iotsitewise:opcuacollector:1",
    "capabilitySyncStatus": "OUT_OF_SYNC"
}
```
For more information, see [OPC UA data sources for AWS IoT SiteWise Edge gateways](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/configure-sources-opcua.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [UpdateGatewayCapabilityConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/update-gateway-capability-configuration.html) in *AWS CLI Command Reference*.

## update-gateway

<a name="iotsitewise_UpdateGateway_cli_topic"></a>

The following code example shows how to use update-gateway.

AWS CLI
To update a gateway's name
The following update-gateway example updates a gateway's name.

```
aws iotsitewise update-gateway \
    --gateway-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --gateway-name {{ExampleCorpGateway1}}
```
This command produces no output.
For more information, see [Ingesting data using a gateway](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/gateways.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [UpdateGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/update-gateway.html) in *AWS CLI Command Reference*.

## update-portal

<a name="iotsitewise_UpdatePortal_cli_topic"></a>

The following code example shows how to use update-portal.

AWS CLI
To update a portal's details
The following update-portal example updates a web portal for a wind farm company.

```
aws iotsitewise update-portal \
    --portal-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --portal-name {{WindFarmPortal}} \
    --portal-description {{"A portal that contains wind farm projects for Example Corp."}} \
    --portal-contact-email {{support@example.com}} \
    --role-arn {{arn:aws:iam::123456789012:role/MySiteWiseMonitorServiceRole}}
```
Output:

```
{
    "portalStatus": {
        "state": "UPDATING"
    }
}
```
For more information, see [Administering your portals](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/administer-portals.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [UpdatePortal](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/update-portal.html) in *AWS CLI Command Reference*.
