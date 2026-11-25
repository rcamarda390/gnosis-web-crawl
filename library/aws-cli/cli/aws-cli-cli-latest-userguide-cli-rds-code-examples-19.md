---
title: "Amazon RDS examples using AWS CLI: create-db-proxy (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: create-db-proxy (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-20.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: create-db-proxy (cont. 1).

## create-db-proxy (cont. 1)

```
{
    "DBProxy": {
        "DBProxyName": "proxyExample",
        "DBProxyArn": "arn:aws:rds:us-west-2:123456789012:db-proxy:prx-0123a01b12345c0ab",
        "EngineFamily": "MYSQL",
        "VpcId": "vpc-1234567",
        "VpcSecurityGroupIds": [
            "sg-1234",
            "sg-5678",
            "sg-9101"
        ],
        "VpcSubnetIds": [
            "subnetgroup1",
            "subnetgroup2"
        ],
        "Auth": [
            {
                "Description": "proxydescription1",
                "AuthScheme": "SECRETS",
                "SecretArn": "arn:aws:secretsmanager:us-west-2:123456789012:secret:proxysecret1-Abcd1e",
                "IAMAuth": "DISABLED"
            }
        ],
        "RoleArn": "arn:aws:iam::12345678912:role/ProxyRole",
        "Endpoint": "proxyExample.proxy-ab0cd1efghij.us-west-2.rds.amazonaws.com",
        "RequireTLS": false,
        "IdleClientTimeout": 1800,
        "DebugLogging": false,
        "CreatedDate": "2023-04-05T16:09:33.452000+00:00",
        "UpdatedDate": "2023-04-13T01:49:38.568000+00:00"
    }
}
```
For more information, see [Creating an RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy-creating.html) in the *Amazon RDS User Guide* and [Creating an RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-proxy-creating.html) in the *Amazon Aurora User Guide*.
+  For API details, see [CreateDbProxy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/create-db-proxy.html) in *AWS CLI Command Reference*.

## create-db-security-group

<a name="rds_CreateDbSecurityGroup_cli_topic"></a>

The following code example shows how to use create-db-security-group.

AWS CLI
To create an Amazon RDS DB security group
The following create-db-security-group example creates a new Amazon RDS DB security group.

```
aws rds create-db-security-group \
    --db-security-group-name {{mysecgroup}} \
    --db-security-group-description {{"My Test Security Group"}}
```
In the example, the new DB security group is named mysecgroup and has a description.
Output:

```
{
    "DBSecurityGroup": {
        "OwnerId": "123456789012",
        "DBSecurityGroupName": "mysecgroup",
        "DBSecurityGroupDescription": "My Test Security Group",
        "VpcId": "vpc-a1b2c3d4",
        "EC2SecurityGroups": [],
        "IPRanges": [],
        "DBSecurityGroupArn": "arn:aws:rds:us-west-2:123456789012:secgrp:mysecgroup"
    }
}
```
For more information, see [Controlling access with security groups](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.RDSSecurityGroups.html) in the *Amazon RDS User Guide*.
+  For API details, see [CreateDbSecurityGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/create-db-security-group.html) in *AWS CLI Command Reference*.
