---
title: "Amazon Glacier examples using AWS CLI: complete-multipart-upload"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Glacier examples using AWS CLI: complete-multipart-upload."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-3.md
---

# Amazon Glacier examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Glacier examples using AWS CLI: complete-multipart-upload.

## complete-multipart-upload

<a name="glacier_CompleteMultipartUpload_cli_topic"></a>

The following code example shows how to use complete-multipart-upload.

AWS CLI
To complete a multipart upload
The following complete-multipart-upload example completes multipart upload for a 3 MiB archive.

```
aws glacier complete-multipart-upload \
    --archive-size {{3145728}} \
    --checksum {{9628195fcdbcbbe76cdde456d4646fa7de5f219fb39823836d81f0cc0e18aa67}} \
    --upload-id {{19gaRezEXAMPLES6Ry5YYdqthHOC_kGRCT03L9yetr220UmPtBYKk-OssZtLqyFu7sY1_lR7vgFuJV6NtcV5zpsJ}} \
    {{-}}-account-id - \
    --vault-name {{my-vault}}
```
Output:

## complete-multipart-upload (cont. 1)

```
{
    "location": "/123456789012/vaults/my-vault/archives/kKB7ymWJVpPSwhGP6ycSOAekp9ZYe_--zM_mw6k76ZFGEIWQX-ybtRDvc2VkPSDtfKmQrj0IRQLSGsNuDp-AJVlu2ccmDSyDUmZwKbwbpAdGATGDiB3hHO0bjbGehXTcApVud_wyDw",
    "checksum": "9628195fcdbcbbe76cdde456d4646fa7de5f219fb39823836d81f0cc0e18aa67",
    "archiveId": "kKB7ymWJVpPSwhGP6ycSOAekp9ZYe_--zM_mw6k76ZFGEIWQX-ybtRDvc2VkPSDtfKmQrj0IRQLSGsNuDp-AJVlu2ccmDSyDUmZwKbwbpAdGATGDiB3hHO0bjbGehXTcApVud_wyDw"
}
```
Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
The upload ID is returned by the aws glacier initiate-multipart-upload command and can also be obtained by using aws glacier list-multipart-uploads. The checksum parameter takes a SHA-256 tree hash of the archive in hexadecimal.
For more information on multipart uploads to Amazon Glacier using the AWS CLI, including instructions on calculating a tree hash, see [Using Amazon Glacier in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-glacier.md) in the *AWS CLI User Guide*.
For more information, see [Uploading Large Archives in Parts (Multipart Upload)](https://docs.aws.amazon.com/amazonglacier/latest/dev/uploading-archive-mpu.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [CompleteMultipartUpload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/complete-multipart-upload.html) in *AWS CLI Command Reference*.

## complete-vault-lock

<a name="glacier_CompleteVaultLock_cli_topic"></a>

The following code example shows how to use complete-vault-lock.

AWS CLI
To complete an in-progress vault lock process
The following complete-vault-lock example completes the in-progress locking progress for the specified vault and sets the lock state of the vault lock to Locked. You get the value for the lock-id parameter when you run initiate-lock-process.

```
aws glacier complete{{-}}vault-lock \
    --account-id - \
    --vault-name {{MyVaultName}} \
    --lock-id {{9QZgEXAMPLEPhvL6xEXAMPLE}}
```
This command produces no output.
For more information, see [Complete Vault Lock (POST lockId)](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-CompleteVaultLock.html) in the *Amazon Glacier API Developer Guide*.
+  For API details, see [CompleteVaultLock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/complete-vault-lock.html) in *AWS CLI Command Reference*.

## create-vault

<a name="glacier_CreateVault_cli_topic"></a>

The following code example shows how to use create-vault.

AWS CLI
To create a vault
The following create-vault example creates a new vault named my-vault.

```
aws glacier create-vault \
    --vault-name {{my-vault}} \
    {{-}}-account-id -
```
Output:

```
{
    "location": "/123456789012/vaults/my-vault"
}
```
Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
For more information, see [Creating a Vault in Amazon Glacier Using the AWS Command Line Interface](https://docs.aws.amazon.com/amazonglacier/latest/dev/creating-vaults-cli.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [CreateVault](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/create-vault.html) in *AWS CLI Command Reference*.
