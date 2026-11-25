---
title: "AWS Backup examples using AWS CLI: get-backup-plan"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_backup_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Backup examples using AWS CLI: get-backup-plan."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-backup-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-backup-code-examples-3.md
---

# AWS Backup examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_backup_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Backup examples using AWS CLI: get-backup-plan.

## get-backup-plan

<a name="backup_GetBackupPlan_cli_topic"></a>

The following code example shows how to use get-backup-plan.

AWS CLI
To get the details of a backup plan
The following get-backup-plan example displays the details of the specified backup plan.

```
aws backup get-backup-plan \
    --backup-plan-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "BackupPlan": {
        "BackupPlanName": "Example-Backup-Plan",
        "Rules": [
            {
                "RuleName": "DailyBackups",
                "TargetBackupVaultName": "Default",
                "ScheduleExpression": "cron(0 5 ? * * *)",
                "StartWindowMinutes": 480,
                "CompletionWindowMinutes": 10080,
                "Lifecycle": {
                    "DeleteAfterDays": 35
                },
                "RuleId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
            }
        ]
    },
    "BackupPlanId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "BackupPlanArn": "arn:aws:backup:us-west-2:123456789012:backup-plan:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "VersionId": "NjQ2ZTZkODktMGVhNy00MmQ0LWE4YjktZTkwNTQ3OTkyYTcw",
    "CreationDate": 1568926091.57
}
```
For more information, see [Creating a Backup Plan](https://docs.aws.amazon.com/aws-backup/latest/devguide/creating-a-backup-plan.html) in the *AWS Backup Developer Guide*.
+  For API details, see [GetBackupPlan](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/backup/get-backup-plan.html) in *AWS CLI Command Reference*.

## list-backup-jobs

<a name="backup_ListBackupJobs_cli_topic"></a>

The following code example shows how to use list-backup-jobs.

AWS CLI
Example 1: To list all backup jobs
The following list-backup-jobs example returns metadata about your backup jobs in your AWS account.

```
aws backup list-backup-jobs
```
Output:

## list-backup-jobs (cont. 1)

```
{
    "BackupJobs": [
        {
            "BackupJobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "BackupVaultName": "Default",
            "BackupVaultArn": "arn:aws:backup:us-west-2:123456789012:backup-vault:Default",
            "ResourceArn": "arn:aws:ec2:us-west-2:123456789012:instance/i-12345678901234567",
            "CreationDate": 1600721892.929,
            "State": "CREATED",
            "PercentDone": "0.0",
            "IamRoleArn": "arn:aws:iam::123456789012:role/service-role/AWSBackupDefaultServiceRole",
            "StartBy": 1600725492.929,
            "ResourceType": "EC2"
        },
        {
            "BackupJobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "BackupVaultName": "Default",
            "BackupVaultArn": "arn:aws:backup:us-west-2:123456789012:backup-vault:Default",
            "RecoveryPointArn": "arn:aws:backup:us-west-2:123456789012:recovery-point:a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "ResourceArn": "arn:aws:elasticfilesystem:us-west-2:123456789012:file-system/fs-12345678",
            "CreationDate": 1600721724.77,
            "CompletionDate": 1600721744.488,
            "State": "COMPLETED",
            "PercentDone": "100.0",
            "BackupSizeInBytes": 71,
            "IamRoleArn": "arn:aws:iam::123456789012:role/service-role/AWSBackupDefaultServiceRole",
            "StartBy": 1600725324.77,
            "ResourceType": "EFS"
        }
    ]
}
```
For more information, see [Monitoring AWS Backup](https://docs.aws.amazon.com/aws-backup/latest/devguide/monitoring.html) in the *AWS Backup Developer Guide*.
Example 2: To list completed backup jobs
The following list-backup-jobs example returns metadata about your completed backup jobs in your AWS account.

```
aws backup list-backup-jobs \
    --by-state {{COMPLETED}}
```
Output:
