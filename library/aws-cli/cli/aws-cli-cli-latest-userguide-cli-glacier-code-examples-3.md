---
title: "Amazon Glacier examples using AWS CLI: delete-archive"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Glacier examples using AWS CLI: delete-archive."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-4.md
---

# Amazon Glacier examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Glacier examples using AWS CLI: delete-archive.

## delete-archive

<a name="glacier_DeleteArchive_cli_topic"></a>

The following code example shows how to use delete-archive.

AWS CLI
To delete an archive from a vault
The following delete-archive example removes the specified archive from example_vault.

```
aws glacier delete-archive \
    --account-id {{123456789012}}  \
    --vault-name {{example_vault}} \
    --archive-id {{Sc0u9ZP8yaWkmh-XGlIvAVprtLhaLCGnNwNl5I5x9HqPIkX5mjc0DrId3Ln-Gi_k2HzmlIDZUz117KSdVMdMXLuFWi9PJUitxWO73edQ43eTlMWkH0pd9zVSAuV_XXZBVhKhyGhJ7w}}
```
This command produces no output.
For more information, see [Deleting an Archive in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/deleting-an-archive.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [DeleteArchive](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/delete-archive.html) in *AWS CLI Command Reference*.

## delete-vault-access-policy

<a name="glacier_DeleteVaultAccessPolicy_cli_topic"></a>

The following code example shows how to use delete-vault-access-policy.

AWS CLI
To remove the access policy of a vault
The following delete-vault-access-policy example removes the access policy for the specified vault.

```
aws glacier delete-vault-access-policy \
    --account-id {{123456789012}} \
    --vault-name {{example_vault}}
```
This command produces no output.
For more information, see [Vault Access Policies](https://docs.aws.amazon.com/amazonglacier/latest/dev/vault-access-policy.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [DeleteVaultAccessPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/delete-vault-access-policy.html) in *AWS CLI Command Reference*.

## delete-vault-notifications

<a name="glacier_DeleteVaultNotifications_cli_topic"></a>

The following code example shows how to use delete-vault-notifications.

AWS CLI
To remove the SNS notifications for a vault
The following delete-vault-notifications example removes notifications sent by Amazon Simple Notification Service (Amazon SNS) for the specified vault.

```
aws glacier delete-vault-notifications \
    --account-id {{123456789012}} \
    --vault-name {{example_vault}}
```
This command produces no output.
For more information, see [Configuring Vault Notifications in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/configuring-notifications.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [DeleteVaultNotifications](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/delete-vault-notifications.html) in *AWS CLI Command Reference*.

## delete-vault

<a name="glacier_DeleteVault_cli_topic"></a>

The following code example shows how to use delete-vault.

AWS CLI
To delete a vault
The following delete-vault example deletes a vault named my-vault.

```
aws glacier delete-vault \
    --vault-name {{my-vault}} \
    {{-}}-account-id -
```
This command produces no output. Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
For more information, see [Deleting a Vault in Amazon Glacier Using the AWS Command Line Interface](https://docs.aws.amazon.com/amazonglacier/latest/dev/deleting-vaults-cli.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [DeleteVault](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/delete-vault.html) in *AWS CLI Command Reference*.
