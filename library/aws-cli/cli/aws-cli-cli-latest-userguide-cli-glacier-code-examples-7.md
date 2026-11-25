---
title: "Amazon Glacier examples using AWS CLI: initiate-multipart-upload"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Glacier examples using AWS CLI: initiate-multipart-upload."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-8.md
---

# Amazon Glacier examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Glacier examples using AWS CLI: initiate-multipart-upload.

## initiate-multipart-upload

<a name="glacier_InitiateMultipartUpload_cli_topic"></a>

The following code example shows how to use initiate-multipart-upload.

AWS CLI
To start a multipart upload
The following initiate-multipart-upload example initiates a multipart upload to a vault named my-vault with a part size of 1 MiB (1024 x 1024 bytes) per file.

```
aws glacier initiate{{-}}multipart-upload \
    --account-id - \
    --part-size {{1048576}} \
    --vault-name {{my-vault}} \
    --archive-description {{"multipart upload test"}}
```
Output:

```
{
    "location": "/123456789012/vaults/my-vault/multipart-uploads/19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ",
    "uploadId": "19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ"
}
```
The archive description parameter is optional. Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
This command outputs an upload ID when successful. Use the upload ID when uploading each part of your archive with aws glacier upload-multipart-part. For more information on multipart uploads to Amazon Glacier using the AWS CLI, see [Using Amazon Glacier in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-glacier.md) in the *AWS CLI User Guide*.
+  For API details, see [InitiateMultipartUpload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/initiate-multipart-upload.html) in *AWS CLI Command Reference*.

## initiate-vault-lock

<a name="glacier_InitiateVaultLock_cli_topic"></a>

The following code example shows how to use initiate-vault-lock.

AWS CLI
To initiate the vault locking process
The following initiate-vault-lock example installs a vault lock policy on the specified vault and sets the lock state of the vault lock to InProgress. You must complete the process by calling complete-vault-lock within 24 hours to set the state of the vault lock to Locked.

```
aws glacier initiate{{-}}vault-lock \
    --account-id - \
    --vault-name {{MyVaultName}} \
    --policy {{file://vault_lock_policy.json}}
```
Contents of vault_lock_policy.json:

```
{"Policy":"{\"Version\":\"2012-10-17\",\"Statement\":[{\"Sid\":\"Define-vault-lock\",\"Effect\":\"Deny\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:root\"},\"Action\":\"glacier:DeleteArchive\",\"Resource\":\"arn:aws:glacier:us-west-2:123456789012:vaults/examplevault\",\"Condition\":{\"NumericLessThanEquals\":{\"glacier:ArchiveAgeinDays\":\"365\"}}}]}"}
```
Output:

```
{
    "lockId": "9QZgEXAMPLEPhvL6xEXAMPLE"
}
```
The output is the vault lock ID that you can use to complete the vault lock process.
For more information, see [Initiate Vault Lock (POST lock-policy)](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-InitiateVaultLock.html) in the *Amazon Glacier API Developer Guide*.
+  For API details, see [InitiateVaultLock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/initiate-vault-lock.html) in *AWS CLI Command Reference*.

## list-jobs

<a name="glacier_ListJobs_cli_topic"></a>

The following code example shows how to use list-jobs.

AWS CLI
To list the jobs for a vault
The following list-jobs example lists in-progress and recently completed jobs for a vault named my-vault.

```
aws glacier list{{-}}jobs \
    --account-id - \
    --vault-name {{my-vault}}
```
Output:
