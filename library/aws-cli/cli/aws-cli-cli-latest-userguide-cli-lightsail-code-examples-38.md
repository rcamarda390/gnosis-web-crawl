---
title: "Lightsail examples using AWS CLI: get-instances (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: get-instances (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-37.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-39.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: get-instances (cont. 2).

## get-instances (cont. 2)

For more information, see [Virtual private server instances in Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-instances-virtual-private-servers-in-amazon-lightsail.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [GetInstances](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/get-instances.html) in *AWS CLI Command Reference*.

## get-key-pair

<a name="lightsail_GetKeyPair_cli_topic"></a>

The following code example shows how to use get-key-pair.

AWS CLI
To get information about a key pair
The following get-key-pair example displays details about the specified key pair.

```
aws lightsail get-key-pair \
    --key-pair-name {{MyKey1}}
```
Output:

```
{
    "keyPair": {
        "name": "MyKey1",
        "arn": "arn:aws:lightsail:us-west-2:123456789012:KeyPair/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "supportCode": "6EXAMPLE3362/MyKey1",
        "createdAt": 1571255026.975,
        "location": {
            "availabilityZone": "all",
            "regionName": "us-west-2"
        },
        "resourceType": "KeyPair",
        "tags": [],
        "fingerprint": "00:11:22:33:44:55:66:77:88:99:aa:bb:cc:dd:ee:ff:gg:hh:ii:jj"
    }
}
```
For more information, see [Manage SSH key pairs and connect to your Lightsail instances](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-ssh-in-amazon-lightsail.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [GetKeyPair](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/get-key-pair.html) in *AWS CLI Command Reference*.

## get-key-pairs

<a name="lightsail_GetKeyPairs_cli_topic"></a>

The following code example shows how to use get-key-pairs.

AWS CLI
To get information about all key pairs
The following get-key-pairs example displays details about all of the key pairs in the configured AWS Region.

```
aws lightsail get-key-pairs
```
Output:

```
{
    "keyPairs": [
        {
            "name": "MyKey1",
            "arn": "arn:aws:lightsail:us-west-2:123456789012:KeyPair/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "supportCode": "6EXAMPLE3362/MyKey1",
            "createdAt": 1571255026.975,
            "location": {
                "availabilityZone": "all",
                "regionName": "us-west-2"
            },
            "resourceType": "KeyPair",
            "tags": [],
            "fingerprint": "00:11:22:33:44:55:66:77:88:99:aa:bb:cc:dd:ee:ff:gg:hh:ii:jj"
        }
    ]
}
```
For more information, see [Manage SSH key pairs and connect to your Lightsail instances](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-ssh-in-amazon-lightsail.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [GetKeyPairs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/get-key-pairs.html) in *AWS CLI Command Reference*.

## get-load-balancer-tls-certificates

<a name="lightsail_GetLoadBalancerTlsCertificates_cli_topic"></a>

The following code example shows how to use get-load-balancer-tls-certificates.

AWS CLI
To get information about TLS certificates for a load balancer
The following get-load-balancer-tls-certificates example displays details about the TLS certificates for the specified load balancer.

```
aws lightsail get-load-balancer-tls-certificates \
    --load-balancer-name {{LoadBalancer-1}}
```
Output:
