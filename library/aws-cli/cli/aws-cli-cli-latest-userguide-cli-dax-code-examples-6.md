---
title: "DAX examples using AWS CLI: describe-parameters"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dax_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use DAX examples using AWS CLI: describe-parameters."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dax-code-examples-7.md
---

# DAX examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dax_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DAX examples using AWS CLI: describe-parameters.

## describe-parameters

<a name="dax_DescribeParameters_cli_topic"></a>

The following code example shows how to use describe-parameters.

AWS CLI
To describe the parameters defined in a DAX parameter group
The following describe-parameters example retrieves details about the parameters that are defined in the specified DAX parameter group.

```
aws dax describe-parameters \
    --parameter-group-name {{default.dax1.0}}
```
Output:

```
{
    "Parameters": [
        {
            "ParameterName": "query-ttl-millis",
            "ParameterType": "DEFAULT",
            "ParameterValue": "300000",
            "NodeTypeSpecificValues": [],
            "Description": "Duration in milliseconds for queries to remain cached",
            "Source": "user",
            "DataType": "integer",
            "AllowedValues": "0-",
            "IsModifiable": "TRUE",
            "ChangeType": "IMMEDIATE"
        },
        {
            "ParameterName": "record-ttl-millis",
            "ParameterType": "DEFAULT",
            "ParameterValue": "300000",
            "NodeTypeSpecificValues": [],
            "Description": "Duration in milliseconds for records to remain valid in cache (Default: 0 = infinite)",
            "Source": "user",
            "DataType": "integer",
            "AllowedValues": "0-",
            "IsModifiable": "TRUE",
            "ChangeType": "IMMEDIATE"
        }
    ]
}
```
For more information, see [Managing DAX Clusters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [DescribeParameters](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dax/describe-parameters.html) in *AWS CLI Command Reference*.

## describe-subnet-groups

<a name="dax_DescribeSubnetGroups_cli_topic"></a>

The following code example shows how to use describe-subnet-groups.

AWS CLI
To describe subnet groups defined in DAX
The following describe-subnet-groups example retrieves details for the subnet groups defined in DAX.

```
aws dax describe-subnet-groups
```
Output:

```
{
    "SubnetGroups": [
        {
            "SubnetGroupName": "default",
            "Description": "Default CacheSubnetGroup",
            "VpcId": "vpc-ee70a196",
            "Subnets": [
                {
                    "SubnetIdentifier": "subnet-874953af",
                    "SubnetAvailabilityZone": "us-west-2d"
                },
                {
                    "SubnetIdentifier": "subnet-bd3d1fc4",
                    "SubnetAvailabilityZone": "us-west-2a"
                },
                {
                    "SubnetIdentifier": "subnet-72c2ff28",
                    "SubnetAvailabilityZone": "us-west-2c"
                },
                {
                    "SubnetIdentifier": "subnet-09e6aa42",
                    "SubnetAvailabilityZone": "us-west-2b"
                }
            ]
        }
    ]
}
```
For more information, see [Managing DAX Clusters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.concepts.cluster.html#DAX.concepts.cluster.security) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [DescribeSubnetGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dax/describe-subnet-groups.html) in *AWS CLI Command Reference*.

## increase-replication-factor

<a name="dax_IncreaseReplicationFactor_cli_topic"></a>

The following code example shows how to use increase-replication-factor.

AWS CLI
To increase the replication factor for a DAX cluster
The following increase-replication-factor example increases the specified DAX cluster's replication factor to 3.

```
aws dax increase-replication-factor \
    --cluster-name {{daxcluster}} \
    --new-replication-factor {{3}}
```
Output:
