---
title: "Amazon Glacier examples using AWS CLI: list-vaults"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Glacier examples using AWS CLI: list-vaults."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glacier-code-examples-11.md
---

# Amazon Glacier examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_glacier_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Glacier examples using AWS CLI: list-vaults.

## list-vaults

<a name="glacier_ListVaults_cli_topic"></a>

The following code example shows how to use list-vaults.

AWS CLI
To list the vaults
The following list-vaults example lists the vaults in the default account and region.

```
aws glacier list{{-}}vaults \
    --account-id -
```
Output:

```
{
    "VaultList": [
        {
            "SizeInBytes": 3178496,
            "VaultARN": "arn:aws:glacier:us-west-2:0123456789012:vaults/my-vault",
            "LastInventoryDate": "2015-04-07T00:26:19.028Z",
            "VaultName": "my-vault",
            "NumberOfArchives": 1,
            "CreationDate": "2015-04-06T21:23:45.708Z"
        }
    ]
}
```
Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
For more information, see [Retrieving Vault Metadata in Amazon Glacier](https://docs.aws.amazon.com/amazonglacier/latest/dev/retrieving-vault-info.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [ListVaults](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/list-vaults.html) in *AWS CLI Command Reference*.

## purchase-provisioned-capacity

<a name="glacier_PurchaseProvisionedCapacity_cli_topic"></a>

The following code example shows how to use purchase-provisioned-capacity.

AWS CLI
To purchase a provisioned capacity unit
The following purchase-provisioned-capacity example purchases a provisioned capacity unit.

```
aws glacier purchase-provisioned-capacity \
    --account-id {{123456789012}}
```
Output:

```
{
    "capacityId": "HpASAuvfRFiVDbOjMfEIcr8K"
}
```
For more information, see [Retrieving Amazon Glacier Archives](https://docs.aws.amazon.com/amazonglacier/latest/dev/downloading-an-archive-two-steps.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [PurchaseProvisionedCapacity](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/purchase-provisioned-capacity.html) in *AWS CLI Command Reference*.

## remove-tags-from-vault

<a name="glacier_RemoveTagsFromVault_cli_topic"></a>

The following code example shows how to use remove-tags-from-vault.

AWS CLI
To remove a tag from a vault
The following remove-tags-from-vault example removes a tag with the key date from a vault named my-vault.

```
aws glacier remove{{-}}tags-from-vault \
    --account-id - \
    --vault-name {{my-vault}} \
    --tag-keys {{date}}
```
This command produces no output.
Amazon Glacier requires an account ID argument when performing operations, but you can use a hyphen to specify the in-use account.
For more information, see [Tagging Amazon Glacier Resources](https://docs.aws.amazon.com/amazonglacier/latest/dev/tagging.html) in the *Amazon Glacier Developer Guide*.
+  For API details, see [RemoveTagsFromVault](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glacier/remove-tags-from-vault.html) in *AWS CLI Command Reference*.
