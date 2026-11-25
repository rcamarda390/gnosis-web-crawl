---
title: "Lightsail examples using AWS CLI: attach-static-ip"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: attach-static-ip."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-5.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: attach-static-ip.

## attach-static-ip

<a name="lightsail_AttachStaticIp_cli_topic"></a>

The following code example shows how to use attach-static-ip.

AWS CLI
To attach a static IP to an instance
The following attach-static-ip example attaches static IP StaticIp-1 to instance MEAN-1.

```
aws lightsail attach-static-ip \
    --static-ip-name {{StaticIp-1}} \
    --instance-name {{MEAN-1}}
```
Output:

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "StaticIp-1",
            "resourceType": "StaticIp",
            "createdAt": 1571072569.375,
            "location": {
                "availabilityZone": "all",
                "regionName": "us-west-2"
            },
            "isTerminal": true,
            "operationDetails": "MEAN-1",
            "operationType": "AttachStaticIp",
            "status": "Succeeded",
            "statusChangedAt": 1571072569.375
        },
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "resourceName": "MEAN-1",
            "resourceType": "Instance",
            "createdAt": 1571072569.376,
            "location": {
                "availabilityZone": "us-west-2a",
                "regionName": "us-west-2"
            },
            "isTerminal": true,
            "operationDetails": "StaticIp-1",
            "operationType": "AttachStaticIp",
            "status": "Succeeded",
            "statusChangedAt": 1571072569.376
        }
    ]
}
```
For more information, see [Create and attach a static IP to your Lightsail instance](https://docs.aws.amazon.com/lightsail/latest/userguide/lightsail-create-static-ip.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [AttachStaticIp](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/attach-static-ip.html) in *AWS CLI Command Reference*.

## close-instance-public-ports

<a name="lightsail_CloseInstancePublicPorts_cli_topic"></a>

The following code example shows how to use close-instance-public-ports.

AWS CLI
To close firewall ports for an instance
The following close-instance-public-ports example closes TCP port 22 on instance MEAN-2.

```
aws lightsail close-instance-public-ports \
    --instance-name {{MEAN-2}} \
    --port-info {{fromPort=22,protocol=TCP,toPort=22}}
```
Output:

```
{
    "operation": {
        "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "resourceName": "MEAN-2",
        "resourceType": "Instance",
        "createdAt": 1571072845.737,
        "location": {
            "availabilityZone": "us-west-2a",
            "regionName": "us-west-2"
        },
        "isTerminal": true,
        "operationDetails": "22/tcp",
        "operationType": "CloseInstancePublicPorts",
        "status": "Succeeded",
        "statusChangedAt": 1571072845.737
    }
}
```
For more information, see [Control instance traffic with firewalls in Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-firewall-and-port-mappings-in-amazon-lightsail.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [CloseInstancePublicPorts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/close-instance-public-ports.html) in *AWS CLI Command Reference*.
