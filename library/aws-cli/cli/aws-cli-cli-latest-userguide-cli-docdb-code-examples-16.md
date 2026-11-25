---
title: "Amazon DocumentDB examples using AWS CLI: describe-db-subnet-groups"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon DocumentDB examples using AWS CLI: describe-db-subnet-groups."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-docdb-code-examples-17.md
---

# Amazon DocumentDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_docdb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon DocumentDB examples using AWS CLI: describe-db-subnet-groups.

## describe-db-subnet-groups

<a name="docdb_DescribeDbSubnetGroups_cli_topic"></a>

The following code example shows how to use describe-db-subnet-groups.

AWS CLI
To retrieve a list of Amazon DocumentDB subnet descriptions
The following describe-db-subnet-groups example describes details for the Amazon DocumentDB subnet named default.

```
aws docdb describe-db-subnet-groups \
    --db-subnet-group-name {{default}}
```
Output:

## describe-db-subnet-groups (cont. 1)

```
{
    "DBSubnetGroups": [
        {
            "VpcId": "vpc-91280df6",
            "DBSubnetGroupArn": "arn:aws:rds:us-west-2:123456789012:subgrp:default",
            "Subnets": [
                {
                    "SubnetIdentifier": "subnet-4e26d263",
                    "SubnetStatus": "Active",
                    "SubnetAvailabilityZone": {
                        "Name": "us-west-2a"
                    }
                },
                {
                    "SubnetIdentifier": "subnet-afc329f4",
                    "SubnetStatus": "Active",
                    "SubnetAvailabilityZone": {
                        "Name": "us-west-2c"
                    }
                },
                {
                    "SubnetIdentifier": "subnet-53ab3636",
                    "SubnetStatus": "Active",
                    "SubnetAvailabilityZone": {
                        "Name": "us-west-2d"
                    }
                },
                {
                    "SubnetIdentifier": "subnet-991cb8d0",
                    "SubnetStatus": "Active",
                    "SubnetAvailabilityZone": {
                        "Name": "us-west-2b"
                    }
                }
            ],
            "DBSubnetGroupName": "default",
            "SubnetGroupStatus": "Complete",
            "DBSubnetGroupDescription": "default"
        }
    ]
}
```
For more information, see [Describing an Amazon DocumentDB subnet group](https://docs.aws.amazon.com/documentdb/latest/devguide/document-db-subnet-group-describe.html) in the *Amazon DocumentDB Developer Guide*.
+  For API details, see [DescribeDbSubnetGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/docdb/describe-db-subnet-groups.html) in *AWS CLI Command Reference*.

## describe-engine-default-cluster-parameters

<a name="docdb_DescribeEngineDefaultClusterParameters_cli_topic"></a>

The following code example shows how to use describe-engine-default-cluster-parameters.

AWS CLI
To describe the default engine and system parameter information for Amazon DocumentDB
The following describe-engine-default-cluster-parameters example displays details for the default engine and system parameter information for the Amazon DocumentDB parameter group docdb3.6.

```
aws docdb describe-engine-default-cluster-parameters \
    --db-parameter-group-family {{docdb3.6}}
```
Output:
