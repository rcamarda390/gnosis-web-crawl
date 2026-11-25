---
title: "Amazon RDS examples using AWS CLI: add-role-to-db-cluster"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: add-role-to-db-cluster."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-4.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: add-role-to-db-cluster.

## add-role-to-db-cluster

<a name="rds_AddRoleToDbCluster_cli_topic"></a>

The following code example shows how to use add-role-to-db-cluster.

AWS CLI
To associate an AWS Identity and Access Management (IAM) role with a DB cluster
The following add-role-to-db-cluster example associates a role with a DB cluster.

```
aws rds add-role-to-db-cluster \
    --db-cluster-identifier {{mydbcluster}} \
    --role-arn {{arn:aws:iam::123456789012:role/RDSLoadFromS3}}
```
This command produces no output.
For more information, see [Associating an IAM role with an Amazon Aurora MySQL DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Integrating.Authorizing.IAM.AddRoleToDBCluster.html) in the *Amazon Aurora User Guide*.
+  For API details, see [AddRoleToDbCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/add-role-to-db-cluster.html) in *AWS CLI Command Reference*.

## add-role-to-db-instance

<a name="rds_AddRoleToDbInstance_cli_topic"></a>

The following code example shows how to use add-role-to-db-instance.

AWS CLI
To associate an AWS Identity and Access Management (IAM) role with a DB instance
The following add-role-to-db-instance example adds the role to an Oracle DB instance named test-instance.

```
aws rds add-role-to-db-instance \
    --db-instance-identifier {{test-instance}} \
    --feature-name {{S3_INTEGRATION}} \
    --role-arn {{arn:aws:iam::123456789012:role/rds-s3-integration-role}}
```
This command produces no output.
For more information, see [Prerequisites for Amazon RDS Oracle Integration with Amazon S3](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/oracle-s3-integration.preparing.html) in the *Amazon RDS User Guide*.
+  For API details, see [AddRoleToDbInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/add-role-to-db-instance.html) in *AWS CLI Command Reference*.

## add-source-identifier-to-subscription

<a name="rds_AddSourceIdentifierToSubscription_cli_topic"></a>

The following code example shows how to use add-source-identifier-to-subscription.

AWS CLI
To add a source identifier to a subscription
The following add-source-identifier-to-subscription example adds another source identifier to an existing subscription.

```
aws rds add-source-identifier-to-subscription \
    --subscription-name {{my-instance-events}} \
    --source-identifier {{test-instance-repl}}
```
Output:

```
{
    "EventSubscription": {
        "SubscriptionCreationTime": "Tue Jul 31 23:22:01 UTC 2018",
        "CustSubscriptionId": "my-instance-events",
        "EventSubscriptionArn": "arn:aws:rds:us-west-2:123456789012:es:my-instance-events",
        "Enabled": false,
        "Status": "modifying",
        "EventCategoriesList": [
            "backup",
            "recovery"
        ],
        "CustomerAwsId": "123456789012",
        "SnsTopicArn": "arn:aws:sns:us-west-2:123456789012:interesting-events",
        "SourceType": "db-instance",
        "SourceIdsList": [
            "test-instance",
            "test-instance-repl"
        ]
    }
}
```
For more information, see [Adding a source identifier to an Amazon RDS event notification subscription](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Events.AddingSource.html) in the *Amazon RDS User Guide*.
+  For API details, see [AddSourceIdentifierToSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/add-source-identifier-to-subscription.html) in *AWS CLI Command Reference*.
