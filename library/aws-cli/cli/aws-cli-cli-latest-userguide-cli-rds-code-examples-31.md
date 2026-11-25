---
title: "Amazon RDS examples using AWS CLI: delete-db-snapshot"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: delete-db-snapshot."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-30.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-32.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: delete-db-snapshot.

## delete-db-snapshot

<a name="rds_DeleteDbSnapshot_cli_topic"></a>

The following code example shows how to use delete-db-snapshot.

AWS CLI
To delete a DB snapshot
The following delete-db-snapshot example deletes the specified DB snapshot.

```
aws rds delete-db-snapshot \
    --db-snapshot-identifier {{mydbsnapshot}}
```
Output:

```
{
    "DBSnapshot": {
        "DBSnapshotIdentifier": "mydbsnapshot",
        "DBInstanceIdentifier": "database-mysql",
        "SnapshotCreateTime": "2019-06-18T22:08:40.702Z",
        "Engine": "mysql",
        "AllocatedStorage": 100,
        "Status": "deleted",
        "Port": 3306,
        "AvailabilityZone": "us-west-2b",
        "VpcId": "vpc-6594f31c",
        "InstanceCreateTime": "2019-04-30T15:45:53.663Z",
        "MasterUsername": "admin",
        "EngineVersion": "5.6.40",
        "LicenseModel": "general-public-license",
        "SnapshotType": "manual",
        "Iops": 1000,
        "OptionGroupName": "default:mysql-5-6",
        "PercentProgress": 100,
        "StorageType": "io1",
        "Encrypted": true,
        "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/AKIAIOSFODNN7EXAMPLE",
        "DBSnapshotArn": "arn:aws:rds:us-west-2:123456789012:snapshot:mydbsnapshot",
        "IAMDatabaseAuthenticationEnabled": false,
        "ProcessorFeatures": [],
        "DbiResourceId": "db-AKIAIOSFODNN7EXAMPLE"
    }
}
```
For more information, see [Deleting a Snapshot](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_DeleteSnapshot.html) in the *Amazon RDS User Guide*.
+  For API details, see [DeleteDbSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/delete-db-snapshot.html) in *AWS CLI Command Reference*.

## delete-db-subnet-group

<a name="rds_DeleteDbSubnetGroup_cli_topic"></a>

The following code example shows how to use delete-db-subnet-group.

AWS CLI
To delete a DB subnet group
The following delete-db-subnet-group example deletes the DB subnet group called mysubnetgroup.

```
aws rds delete-db-subnet-group \
    --db-subnet-group-name {{mysubnetgroup}}
```
This command produces no output.
For more information, see [Working with a DB Instance in a VPC](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.WorkingWithRDSInstanceinaVPC.html) in the *Amazon RDS User Guide*.
+  For API details, see [DeleteDbSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/delete-db-subnet-group.html) in *AWS CLI Command Reference*.

## delete-event-subscription

<a name="rds_DeleteEventSubscription_cli_topic"></a>

The following code example shows how to use delete-event-subscription.

AWS CLI
To delete an event subscription
The following delete-event-subscription example deletes the specified event subscription.

```
aws rds delete-event-subscription \
    --subscription-name {{my-instance-events}}
```
Output:

```
{
    "EventSubscription": {
        "EventSubscriptionArn": "arn:aws:rds:us-west-2:123456789012:es:my-instance-events",
        "CustomerAwsId": "123456789012",
        "Enabled": false,
        "SourceIdsList": [
            "test-instance"
        ],
        "SourceType": "db-instance",
        "EventCategoriesList": [
            "backup",
            "recovery"
        ],
        "SubscriptionCreationTime": "2018-07-31 23:22:01.893",
        "CustSubscriptionId": "my-instance-events",
        "SnsTopicArn": "arn:aws:sns:us-west-2:123456789012:interesting-events",
        "Status": "deleting"
    }
}
```
For more information, see [Deleting an Amazon RDS event notification subscription](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.Deleting.html) in the *Amazon RDS User Guide*.
+  For API details, see [DeleteEventSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/delete-event-subscription.html) in *AWS CLI Command Reference*.
