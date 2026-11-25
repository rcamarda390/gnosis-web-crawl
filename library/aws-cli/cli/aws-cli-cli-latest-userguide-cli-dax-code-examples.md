---
title: "DAX examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dax_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use DAX examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples-2.md
---

# DAX examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dax_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DAX examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with DAX.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-cluster

<a name="dax_CreateCluster_cli_topic"></a>

The following code example shows how to use create-cluster.

AWS CLI
To create a DAX cluster
The following create-cluster example creates a DAX cluster with the specified settings.

```
aws dax create-cluster \
    --cluster-name {{daxcluster}} \
    --node-type {{dax.r4.large}} \
    --replication-factor {{3}} \
    --iam-role-arn {{roleARN}}  \
    --sse-specification {{Enabled=true}}
```
Output:

```
{
    "Cluster": {
        "ClusterName": "daxcluster",
        "ClusterArn": "arn:aws:dax:us-west-2:123456789012:cache/daxcluster",
        "TotalNodes": 3,
        "ActiveNodes": 0,
        "NodeType": "dax.r4.large",
        "Status": "creating",
        "ClusterDiscoveryEndpoint": {
            "Port": 8111
        },
        "PreferredMaintenanceWindow": "thu:13:00-thu:14:00",
        "SubnetGroup": "default",
        "SecurityGroups": [
            {
                "SecurityGroupIdentifier": "sg-1af6e36e",
                "Status": "active"
            }
        ],
        "IamRoleArn": "arn:aws:iam::123456789012:role/DAXServiceRoleForDynamoDBAccess",
        "ParameterGroup": {
            "ParameterGroupName": "default.dax1.0",
            "ParameterApplyStatus": "in-sync",
            "NodeIdsToReboot": []
        },
        "SSEDescription": {
            "Status": "ENABLED"
        }
    }
}
```
For more information, see [Creating a DAX cluster using the AWS CLI](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.cli.html) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [CreateCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dax/create-cluster.html) in *AWS CLI Command Reference*.

## create-parameter-group

<a name="dax_CreateParameterGroup_cli_topic"></a>

The following code example shows how to use create-parameter-group.

AWS CLI
To create a parameter group
The following create-parameter-group example creates a parameter group with the specified settings.

```
aws dax create-parameter-group \
    --parameter-group-name {{daxparametergroup}} \
    --description {{"A new parameter group"}}
```
Output:

```
{
    "ParameterGroup": {
        "ParameterGroupName": "daxparametergroup",
        "Description": "A new parameter group"
    }
}
```
For more information, see [Managing DAX Clusters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html#DAX.cluster-management.custom-settings.ttl) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [CreateParameterGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dax/create-parameter-group.html) in *AWS CLI Command Reference*.
