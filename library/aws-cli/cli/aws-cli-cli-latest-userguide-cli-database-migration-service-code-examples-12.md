---
title: "AWS DMS examples using AWS CLI: delete-replication-subnet-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS DMS examples using AWS CLI: delete-replication-subnet-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-13.md
---

# AWS DMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS DMS examples using AWS CLI: delete-replication-subnet-group.

## delete-replication-subnet-group

<a name="database-migration-service_DeleteReplicationSubnetGroup_cli_topic"></a>

The following code example shows how to use delete-replication-subnet-group.

AWS CLI
To delete a subnet group
The following delete-replication-subnet-group example deletes a subnet group.

```
aws dms delete-replication-subnet-group \
    --replication-subnet-group-identifier {{my-subnet-group}}
```
This command produces no output.
For more information, see [Setting Up a Network for a Replication Instance](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_ReplicationInstance.VPC.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [DeleteReplicationSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/delete-replication-subnet-group.html) in *AWS CLI Command Reference*.

## delete-replication-task

<a name="database-migration-service_DeleteReplicationTask_cli_topic"></a>

The following code example shows how to use delete-replication-task.

AWS CLI
To delete a replication task
The following delete-replication-task example deletes a replication task.

```
aws dms delete-replication-task \
    --replication-task-arn {{arn:aws:dms:us-west-2:123456789012:task:K55IUCGBASJS5VHZJIINA45FII}}
```
Output:

```
{
    "ReplicationTask": {
        "ReplicationTaskIdentifier": "moveit2",
        "SourceEndpointArn": "arn:aws:dms:us-west-2:123456789012:endpoint:6GGI6YPWWGAYUVLKIB732KEVWA",
        "TargetEndpointArn": "arn:aws:dms:us-west-2:123456789012:endpoint:EOM4SFKCZEYHZBFGAGZT3QEC5U",
        "ReplicationInstanceArn": "arn:aws:dms:us-west-2:123456789012:rep:T3OM7OUB5NM2LCVZF7JPGJRNUE",
        "MigrationType": "full-load",
        "Status": "deleting",
        "StopReason": "Stop Reason FULL_LOAD_ONLY_FINISHED",
        "ReplicationTaskCreationDate": 1590524772.505,
        "ReplicationTaskStartDate": 1590789988.677,
        "ReplicationTaskArn": "arn:aws:dms:us-west-2:123456789012:task:K55IUCGBASJS5VHZJIINA45FII"
    }
}
```
For more information, see [Working with AWS DMS Tasks](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tasks.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [DeleteReplicationTask](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/delete-replication-task.html) in *AWS CLI Command Reference*.

## describe-account-attributes

<a name="database-migration-service_DescribeAccountAttributes_cli_topic"></a>

The following code example shows how to use describe-account-attributes.

AWS CLI
To describe account attributes
The following describe-account-attributes example lists the attributes for your AWS account.

```
aws dms describe-account-attributes
```
Output:

```
{
    "AccountQuotas": [
        {
            "AccountQuotaName": "ReplicationInstances",
            "Used": 1,
            "Max": 20
        },
        {
            "AccountQuotaName": "AllocatedStorage",
            "Used": 5,
            "Max": 10000
        }
    ],
    "UniqueAccountIdentifier": "cqahfbfy5xee"
}
```
For more information, see [Quotas for AWS Database Migration Service](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Limits.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [DescribeAccountAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/describe-account-attributes.html) in *AWS CLI Command Reference*.
