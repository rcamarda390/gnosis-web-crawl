---
title: "Amazon RDS examples using AWS CLI: create-db-parameter-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: create-db-parameter-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-19.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: create-db-parameter-group.

## create-db-parameter-group

<a name="rds_CreateDBParameterGroup_cli_topic"></a>

The following code example shows how to use create-db-parameter-group.

AWS CLI
To create a DB parameter group
The following create-db-parameter-group example creates a DB parameter group.

```
aws rds create-db-parameter-group \
    --db-parameter-group-name {{mydbparametergroup}} \
    --db-parameter-group-family {{MySQL5.6}} \
    --description {{"My new parameter group"}}
```
Output:

```
{
    "DBParameterGroup": {
        "DBParameterGroupName": "mydbparametergroup",
        "DBParameterGroupFamily": "mysql5.6",
        "Description": "My new parameter group",
        "DBParameterGroupArn": "arn:aws:rds:us-west-2:123456789012:pg:mydbparametergroup"
    }
}
```
For more information, see [Creating a DB Parameter Group](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithParamGroups.Creating.html) in the *Amazon RDS User Guide*.
+  For API details, see [CreateDBParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/create-db-parameter-group.html) in *AWS CLI Command Reference*.

## create-db-proxy-endpoint

<a name="rds_CreateDbProxyEndpoint_cli_topic"></a>

The following code example shows how to use create-db-proxy-endpoint.

AWS CLI
To create a DB proxy endpoint for an RDS database
The following create-db-proxy-endpoint example creates a DB proxy endpoint.

```
aws rds create-db-proxy-endpoint \
    --db-proxy-name {{proxyExample}} \
    --db-proxy-endpoint-name {{"proxyep1"}} \
    --vpc-subnet-ids {{subnetgroup1}} {{subnetgroup2}}
```
Output:

```
{
    "DBProxyEndpoint": {
        "DBProxyEndpointName": "proxyep1",
        "DBProxyEndpointArn": "arn:aws:rds:us-west-2:123456789012:db-proxy-endpoint:prx-endpoint-0123a01b12345c0ab",
        "DBProxyName": "proxyExample",
        "Status": "creating",
        "VpcId": "vpc-1234567",
        "VpcSecurityGroupIds": [
            "sg-1234",
            "sg-5678"
        ],
        "VpcSubnetIds": [
            "subnetgroup1",
            "subnetgroup2"
        ],
        "Endpoint": "proxyep1.endpoint.proxy-ab0cd1efghij.us-west-2.rds.amazonaws.com",
        "CreatedDate": "2023-04-05T16:09:33.452000+00:00",
        "TargetRole": "READ_WRITE",
        "IsDefault": false
    }
}
```
For more information, see [Creating a proxy endpoint](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy-endpoints.CreatingEndpoint.html) in the *Amazon RDS User Guide* and [Creating a proxy endpoint](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-proxy-endpoints.CreatingEndpoint.html) in the *Amazon Aurora User Guide*.
+  For API details, see [CreateDbProxyEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/create-db-proxy-endpoint.html) in *AWS CLI Command Reference*.

## create-db-proxy

<a name="rds_CreateDbProxy_cli_topic"></a>

The following code example shows how to use create-db-proxy.

AWS CLI
To create a DB proxy for an RDS database
The following create-db-proxy example creates a DB proxy.

```
aws rds create-db-proxy \
    --db-proxy-name {{proxyExample}} \
    --engine-family {{MYSQL}} \
    --auth Description="proxydescription1",AuthScheme="SECRETS",SecretArn="arn:aws:secretsmanager:us-west-2:123456789012:secret:secretName-1234f",IAMAuth="DISABLED",ClientPasswordAuthType="MYSQL_NATIVE_PASSWORD" \
    --role-arn {{arn:aws:iam::123456789012:role/ProxyRole}} \
    --vpc-subnet-ids {{subnetgroup1}} {{subnetgroup2}}
```
Output:
