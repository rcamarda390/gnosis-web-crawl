---
title: "Amazon RDS examples using AWS CLI: create-blue-green-deployment (cont. 3)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: create-blue-green-deployment (cont. 3)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-10.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: create-blue-green-deployment (cont. 3).

## create-blue-green-deployment (cont. 3)

```
{
    "BlueGreenDeployment": {
        "BlueGreenDeploymentIdentifier": "bgd-wi89nwzglccsfake",
        "BlueGreenDeploymentName": "my-blue-green-deployment",
        "Source": "arn:aws:rds:us-west-2:123456789012:cluster:my-aurora-mysql-cluster",
        "SwitchoverDetails": [
            {
                "SourceMember": "arn:aws:rds:us-west-2:123456789012:cluster:my-aurora-mysql-cluster",
                "Status": "PROVISIONING"
            },
            {
                "SourceMember": "arn:aws:rds:us-west-2:123456789012:db:my-aurora-mysql-cluster-1",
                "Status": "PROVISIONING"
            },
            {
                "SourceMember": "arn:aws:rds:us-west-2:123456789012:db:my-aurora-mysql-cluster-2",
                "Status": "PROVISIONING"
            },
            {
                "SourceMember": "arn:aws:rds:us-west-2:123456789012:db:my-aurora-mysql-cluster-3",
                "Status": "PROVISIONING"
            },
            {
                "SourceMember": "arn:aws:rds:us-west-2:123456789012:cluster-endpoint:my-excluded-member-endpoint",
                "Status": "PROVISIONING"
            },
            {
                "SourceMember": "arn:aws:rds:us-west-2:123456789012:cluster-endpoint:my-reader-endpoint",
                "Status": "PROVISIONING"
            }
        ],
        "Tasks": [
            {
                "Name": "CREATING_READ_REPLICA_OF_SOURCE",
                "Status": "PENDING"
            },
            {
                "Name": "DB_ENGINE_VERSION_UPGRADE",
                "Status": "PENDING"
            },
            {
                "Name": "CREATE_DB_INSTANCES_FOR_CLUSTER",
                "Status": "PENDING"
            },
            {
                "Name": "CREATE_CUSTOM_ENDPOINTS",
                "Status": "PENDING"
            }
        ],
        "Status": "PROVISIONING",
        "CreateTime": "2022-02-25T21:12:00.288000+00:00"
    }
}
```

## create-blue-green-deployment (cont. 4)

For more information, see [Creating a blue/green deployment](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/blue-green-deployments-creating.html) in the *Amazon Aurora User Guide*.
+  For API details, see [CreateBlueGreenDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/create-blue-green-deployment.html) in *AWS CLI Command Reference*.

## create-db-cluster-endpoint

<a name="rds_CreateDbClusterEndpoint_cli_topic"></a>

The following code example shows how to use create-db-cluster-endpoint.

AWS CLI
To create a custom DB cluster endpoint
The following create-db-cluster-endpoint example creates a custom DB cluster endpoint and associate it with the specified Aurora DB cluster.

```
aws rds create-db-cluster-endpoint \
    --db-cluster-endpoint-identifier {{mycustomendpoint}} \
    --endpoint-type {{reader}} \
    --db-cluster-identifier {{mydbcluster}} \
    --static-members {{dbinstance1}} {{dbinstance2}}
```
Output:

```
{
    "DBClusterEndpointIdentifier": "mycustomendpoint",
    "DBClusterIdentifier": "mydbcluster",
    "DBClusterEndpointResourceIdentifier": "cluster-endpoint-ANPAJ4AE5446DAEXAMPLE",
    "Endpoint": "mycustomendpoint.cluster-custom-cnpexample.us-west-2.rds.amazonaws.com",
    "Status": "creating",
    "EndpointType": "CUSTOM",
    "CustomEndpointType": "READER",
    "StaticMembers": [
        "dbinstance1",
        "dbinstance2"
    ],
    "ExcludedMembers": [],
    "DBClusterEndpointArn": "arn:aws:rds:us-west-2:123456789012:cluster-endpoint:mycustomendpoint"
}
```
For more information, see [Amazon Aurora Connection Management](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Overview.Endpoints.html) in the *Amazon Aurora User Guide*.
+  For API details, see [CreateDbClusterEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/create-db-cluster-endpoint.html) in *AWS CLI Command Reference*.
