---
title: "Amazon EMR examples using AWS CLI: create-security-configuration (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EMR examples using AWS CLI: create-security-configuration (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-17.md
---

# Amazon EMR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EMR examples using AWS CLI: create-security-configuration (cont. 2).

## create-security-configuration (cont. 2)

```
aws emr create-security-configuration \
    --name {{MySecurityConfig}} \
    --security-configuration '{{{
        "AuthenticationConfiguration": {
            "KerberosConfiguration": {
                "Provider": "ClusterDedicatedKdc",
                "ClusterDedicatedKdcConfiguration": {
                    "TicketLifetimeInHours": 24,
                    "CrossRealmTrustConfiguration": {
                        "Realm": "AD.DOMAIN.COM",
                        "Domain": "ad.domain.com",
                        "AdminServer": "ad.domain.com",
                        "KdcServer": "ad.domain.com"
                    }
                }
            }
        }
    }}}'
```
Output:

```
{
    "CreationDateTime": "2017-03-22T19:32:38.982000-0400",
    "Name": "MySecurityConfig"
}
```
The following create-security-configuration example creates the same security configuration by using the security_configuration.json file.

```
aws emr create-security-configuration \
    --name {{"MySecurityConfig"}} \
    --security-configuration {{file://./security_configuration.json}}
```
Contents of security_configuration.json:

```
{
    "AuthenticationConfiguration": {
        "KerberosConfiguration": {
            "Provider": "ClusterDedicatedKdc",
            "ClusterDedicatedKdcConfiguration": {
                "TicketLifetimeInHours": 24,
                "CrossRealmTrustConfiguration": {
                    "Realm": "AD.DOMAIN.COM",
                    "Domain": "ad.domain.com",
                    "AdminServer": "ad.domain.com",
                    "KdcServer": "ad.domain.com"
                }
            }
        }
    }
}
```
Output:

## create-security-configuration (cont. 3)

```
{
    "CreationDateTime": "2017-03-22T19:32:38.982000-0400",
    "Name": "MySecurityConfig"
}
```
For more information, see [Create a security configuration with the Amazon EMR console or with the AWS CLI](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-create-security-configuration.html) in the *Amazon EMR Management Guide*.
+  For API details, see [CreateSecurityConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/create-security-configuration.html) in *AWS CLI Command Reference*.

## delete-security-configuration

<a name="emr_DeleteSecurityConfiguration_cli_topic"></a>

The following code example shows how to use delete-security-configuration.

AWS CLI
To delete a security configuration in the current region
The following delete-security-configuration example deletes the security configuration named MySecurityConfig in the current region.

```
aws emr delete-security-configuration \
    --name {{MySecurityConfig}}
```
This command produces no output.
For more information, see [Use security configurations to set up Amazon EMR cluster security](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-security-configurations.html) in the *Amazon EMR Management Guide*.
+  For API details, see [DeleteSecurityConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/delete-security-configuration.html) in *AWS CLI Command Reference*.

## describe-cluster

<a name="emr_DescribeCluster_cli_topic"></a>

The following code example shows how to use describe-cluster.

AWS CLI
To describe a cluster
The following describe-cluster example describes the specified cluster.

```
aws emr describe-cluster \
    --cluster-id {{j-XXXXXXXX}}
```
For a release-label based uniform instance groups cluster, the output looks like the following.
Output:
