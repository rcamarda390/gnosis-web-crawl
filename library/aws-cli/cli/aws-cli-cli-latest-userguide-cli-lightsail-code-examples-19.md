---
title: "Lightsail examples using AWS CLI: delete-key-pair"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: delete-key-pair."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-20.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: delete-key-pair.

## delete-key-pair

<a name="lightsail_DeleteKeyPair_cli_topic"></a>

The following code example shows how to use delete-key-pair.

AWS CLI
To delete a key pair
The following delete-key-pair example deletes the specified key pair.

```
aws lightsail delete-key-pair \
    --key-pair-name {{MyPersonalKeyPair}}
```
Output:

```
{
    "operation": {
        "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "resourceName": "MyPersonalKeyPair",
        "resourceType": "KeyPair",
        "createdAt": 1569874626.466,
        "location": {
            "availabilityZone": "all",
            "regionName": "us-west-2"
        },
        "isTerminal": true,
        "operationType": "DeleteKeyPair",
        "status": "Succeeded",
        "statusChangedAt": 1569874626.685
    }
}
```
For more information, see [Control secure instance connectivity with Lightsail SSH keys](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-managing-ssh-keys.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [DeleteKeyPair](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/delete-key-pair.html) in *AWS CLI Command Reference*.

## delete-known-host-keys

<a name="lightsail_DeleteKnownHostKeys_cli_topic"></a>

The following code example shows how to use delete-known-host-keys.

AWS CLI
To delete known host keys from an instance
The following delete-known-host-keys example deletes the known host key from the specified instance.

```
aws lightsail delete-known-host-keys \
    --instance-name {{Instance-1}}
```
Output:

```
{
    "operations": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "resourceName": "Instance-1",
            "resourceType": "Instance",
            "createdAt": 1569874760.201,
            "location": {
                "availabilityZone": "us-west-2a",
                "regionName": "us-west-2"
            },
            "isTerminal": true,
            "operationType": "DeleteKnownHostKeys",
            "status": "Succeeded",
            "statusChangedAt": 1569874760.201
        }
    ]
}
```
For more information, see [Troubleshooting connection issues with the Amazon Lightsail browser-based SSH or RDP client](https://lightsail.aws.amazon.com/ls/docs/en_us/articles/amazon-lightsail-troubleshooting-browser-based-ssh-rdp-client-connection) in the *Lightsail Dev Guide*.
+  For API details, see [DeleteKnownHostKeys](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/delete-known-host-keys.html) in *AWS CLI Command Reference*.

## delete-load-balancer-tls-certificate

<a name="lightsail_DeleteLoadBalancerTlsCertificate_cli_topic"></a>

The following code example shows how to use delete-load-balancer-tls-certificate.

AWS CLI
To delete a TLS certificate for a load balancer
The following delete-load-balancer-tls-certificate example deletes the specifie TLS certificate from the specified load balancer.

```
aws lightsail delete-load-balancer-tls-certificate \
    --load-balancer-name {{MyFirstLoadBalancer}} \
    --certificate-name {{MyFirstCertificate}}
```
Output:
