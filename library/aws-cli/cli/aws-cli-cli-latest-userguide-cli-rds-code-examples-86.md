---
title: "Amazon RDS examples using AWS CLI: remove-option-from-option-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: remove-option-from-option-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-85.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-87.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: remove-option-from-option-group.

## remove-option-from-option-group

<a name="rds_RemoveOptionFromOptionGroup_cli_topic"></a>

The following code example shows how to use remove-option-from-option-group.

AWS CLI
To delete an option from an option group
The following remove-option-from-option-group example removes the OEM option from myoptiongroup.

```
aws rds remove-option-from-option-group \
    --option-group-name {{myoptiongroup}} \
    --options {{OEM}} \
    --apply-immediately
```
Output:

```
{
    "OptionGroup": {
        "OptionGroupName": "myoptiongroup",
        "OptionGroupDescription": "Test",
        "EngineName": "oracle-ee",
        "MajorEngineVersion": "19",
        "Options": [],
        "AllowsVpcAndNonVpcInstanceMemberships": true,
        "OptionGroupArn": "arn:aws:rds:us-west-2:123456789012:og:myoptiongroup"
    }
}
```
For more information, see [Removing an Option from an Option Group](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithOptionGroups.html#USER_WorkingWithOptionGroups.RemoveOption) in the *Amazon Aurora User Guide*.
+  For API details, see [RemoveOptionFromOptionGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/remove-option-from-option-group.html) in *AWS CLI Command Reference*.

## remove-role-from-db-cluster

<a name="rds_RemoveRoleFromDbCluster_cli_topic"></a>

The following code example shows how to use remove-role-from-db-cluster.

AWS CLI
To disassociate an AWS Identity and Access Management (IAM) role from a DB cluster
The following remove-role-from-db-cluster example removes a role from a DB cluster.

```
aws rds remove-role-from-db-cluster \
    --db-cluster-identifier {{mydbcluster}} \
    --role-arn {{arn:aws:iam::123456789012:role/RDSLoadFromS3}}
```
This command produces no output.
For more information, see [Associating an IAM role with an Amazon Aurora MySQL DB cluster](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Integrating.Authorizing.IAM.AddRoleToDBCluster.html) in the *Amazon Aurora User Guide*.
+  For API details, see [RemoveRoleFromDbCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/remove-role-from-db-cluster.html) in *AWS CLI Command Reference*.

## remove-role-from-db-instance

<a name="rds_RemoveRoleFromDbInstance_cli_topic"></a>

The following code example shows how to use remove-role-from-db-instance.

AWS CLI
To disassociate an AWS Identity and Access Management (IAM) role from a DB instance
The following remove-role-from-db-instance example removes the role named rds-s3-integration-role from an Oracle DB instance named test-instance.

```
aws rds remove-role-from-db-instance \
    --db-instance-identifier {{test-instance}} \
    --feature-name {{S3_INTEGRATION}} \
    --role-arn {{arn:aws:iam::123456789012:role/rds-s3-integration-role}}
```
This command produces no output.
For more information, see [Disabling RDS SQL Server Integration with S3](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Appendix.SQLServer.Options.S3-integration.disabling.html) in the *Amazon RDS User Guide*.
+  For API details, see [RemoveRoleFromDbInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/remove-role-from-db-instance.html) in *AWS CLI Command Reference*.
