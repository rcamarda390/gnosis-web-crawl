---
title: "AWS DMS examples using AWS CLI: modify-instance-profile"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS DMS examples using AWS CLI: modify-instance-profile."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-31.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-33.md
---

# AWS DMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS DMS examples using AWS CLI: modify-instance-profile.

## modify-instance-profile

<a name="database-migration-service_ModifyInstanceProfile_cli_topic"></a>

The following code example shows how to use modify-instance-profile.

AWS CLI
To modify an instance profile
The following modify-instance-profile example updates the description and network type of an instance profile.

```
aws dms modify-instance-profile \
    --instance-profile-identifier {{arn:aws:dms:us-west-2:123456789012:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS}} \
    --description {{"Updated instance profile description"}} \
    --network-type {{DUAL}}
```
Output:

```
{
    "InstanceProfile": {
        "InstanceProfileArn": "arn:aws:dms:us-west-2:123456789012:instance-profile:EXAMPLEABCDEFGHIJKLMNOPQRS",
        "KmsKeyArn": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "PubliclyAccessible": false,
        "NetworkType": "DUAL",
        "InstanceProfileName": "example-instance-profile",
        "Description": "Updated instance profile description",
        "InstanceProfileCreationTime": "2026-01-09T12:30:00.000000+00:00",
        "SubnetGroupIdentifier": "example-replication-subnet-group",
        "VpcSecurityGroups": [
            "sg-0123456789abcdef0"
        ]
    }
}
```
For more information, see [Working with instance profiles](https://docs.aws.amazon.com/dms/latest/userguide/instance-profiles.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [ModifyInstanceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/modify-instance-profile.html) in *AWS CLI Command Reference*.

## modify-migration-project

<a name="database-migration-service_ModifyMigrationProject_cli_topic"></a>

The following code example shows how to use modify-migration-project.

AWS CLI
To modify a migration project
The following modify-migration-project example updates the source data provider and description of a migration project.

```
aws dms modify-migration-project \
    --migration-project-identifier {{arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS}} \
    --description {{"Updated migration project description"}} \
    --source-data-provider-descriptors {{DataProviderIdentifier=arn:aws:dms:us-west-2:123456789012:data-provider:EXAMPLEABCDEFGHIJKLMNOPQRS}}
```
Output:
