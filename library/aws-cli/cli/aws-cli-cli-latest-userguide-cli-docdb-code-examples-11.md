---
title: "Amazon DocumentDB examples using AWS CLI: describe-certificates"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: describe-certificates."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-12.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: describe-certificates.

## describe-certificates

<a name="docdb_DescribeCertificates_cli_topic"></a>

The following code example shows how to use describe-certificates.

AWS CLI
To list the available CA certificates
The following describe-certificates example lists the certificate authority (CA) certificates that Amazon DocumentDB provides for TLS connections in the current AWS Region.

```
aws docdb describe-certificates
```
Output:

```
{
    "Certificates": [
        {
            "CertificateIdentifier": "rds-ca-ecc384-g1",
            "CertificateType": "CA",
            "Thumbprint": "24a97b91cbe86911190576c35c36aab4fa7b25de",
            "ValidFrom": "2021-05-25T22:41:55+00:00",
            "ValidTill": "2121-05-25T23:41:55+00:00",
            "CertificateArn": "arn:aws:rds:us-west-2::cert:rds-ca-ecc384-g1"
        },
        {
            "CertificateIdentifier": "rds-ca-rsa4096-g1",
            "CertificateType": "CA",
            "Thumbprint": "9da6fa7fd2ec09c569a400d876b01b0c12759a96",
            "ValidFrom": "2021-05-25T22:38:35+00:00",
            "ValidTill": "2121-05-25T23:38:35+00:00",
            "CertificateArn": "arn:aws:rds:us-west-2::cert:rds-ca-rsa4096-g1"
        },
        {
            "CertificateIdentifier": "rds-ca-rsa2048-g1",
            "CertificateType": "CA",
            "Thumbprint": "2fa77ef894d983ba9d37ad699c84ab0f657be1c8",
            "ValidFrom": "2021-05-25T22:34:57+00:00",
            "ValidTill": "2061-05-25T23:34:57+00:00",
            "CertificateArn": "arn:aws:rds:us-west-2::cert:rds-ca-rsa2048-g1"
        }
    ]
}
```
For more information, see [Updating your Amazon DocumentDB TLS certificates](https://docs.aws.amazon.com/documentdb/latest/devguide/ca_cert_rotation.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [DescribeCertificates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/describe-certificates.html) in *AWS CLI Command Reference*.

## describe-db-cluster-parameter-groups

<a name="docdb_DescribeDbClusterParameterGroups_cli_topic"></a>

The following code example shows how to use describe-db-cluster-parameter-groups.

AWS CLI
To see the details of one or more Amazon DocumentDB cluster parameter groups
The following describe-db-cluster-parameter-groups example displays details for the Amazon DocumentDB cluster parameter group custom3-6-param-grp.

```
aws docdb describe-db-cluster-parameter-groups \
    --db-cluster-parameter-group-name {{custom3-6-param-grp}}
```
Output:

```
{
    "DBClusterParameterGroups": [
        {
            "DBParameterGroupFamily": "docdb3.6",
            "DBClusterParameterGroupArn": "arn:aws:rds:us-west-2:123456789012:cluster-pg:custom3-6-param-grp",
            "Description": "Custom docdb3.6 parameter group",
            "DBClusterParameterGroupName": "custom3-6-param-grp"
        }
    ]
}
```
For more information, see [Viewing Amazon DocumentDB Cluster Parameter Groups](https://docs.aws.amazon.com/documentdb/latest/developerguide/db-cluster-parameter-group-describe.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [DescribeDbClusterParameterGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/describe-db-cluster-parameter-groups.html) in *AWS CLI Command Reference*.

## describe-db-cluster-parameters

<a name="docdb_DescribeDbClusterParameters_cli_topic"></a>

The following code example shows how to use describe-db-cluster-parameters.

AWS CLI
To view the detailed parameter list for an Amazon DocumentDB cluster parameter group.
The following describe-db-cluster-parameters example lists the parameters for the Amazon DocumentDB parameter group custom3-6-param-grp.

```
aws docdb describe-db-cluster-parameters \
    --db-cluster-parameter-group-name {{custom3-6-param-grp}}
```
Output:
