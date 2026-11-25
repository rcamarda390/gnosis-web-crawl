---
title: "AWS KMS examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS KMS examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-31.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-33.md
---

# AWS KMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS KMS examples using AWS CLI: untag-resource.

## untag-resource

<a name="kms_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To delete a tag from a KMS key
The following untag-resource example deletes the tag with the "Purpose" key from a customer managed KMS key.
To specify the KMS key, use the key-id parameter. This example uses a key ID value, but you can use a key ID or key ARN in this command. Before running this command, replace the example key ID with a valid key ID from your AWS account.

```
aws kms untag-resource \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tag-keys '{{Purpose}}'
```
This command produces no output. To view the tags on an AWS KMS KMS key, use the list-resource-tags command.
For more information about using tags in AWS KMS, see [Tagging keys](https://docs.aws.amazon.com/kms/latest/developerguide/tagging-keys.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/untag-resource.html) in *AWS CLI Command Reference*.

## update-alias

<a name="kms_UpdateAlias_cli_topic"></a>

The following code example shows how to use update-alias.

AWS CLI
To associate an alias with a different KMS key
The following update-alias example associates the alias alias/test-key with a different KMS key.
The --alias-name parameter specifies the alias. The alias name value must begin with alias/.The --target-key-id parameter specifies the KMS key to associate with the alias. You don't need to specify the current KMS key for the alias.

```
aws kms update-alias \
    --alias-name alias/test-key \
    --target-key-id a1b2c3d4-5678-90ab-cdef-EXAMPLE11111
```
This command produces no output. To find the alias, use the list-aliases command.
For more information, see [Updating aliases](https://docs.aws.amazon.com/kms/latest/developerguide/alias-update.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [UpdateAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/update-alias.html) in *AWS CLI Command Reference*.

## update-custom-key-store

<a name="kms_UpdateCustomKeyStore_cli_topic"></a>

The following code example shows how to use update-custom-key-store.

AWS CLI
Example 1: To edit the friendly name of a custom key store
The following update-custom-key-store example changes the name of the custom key store. This example works for an AWS CloudHSM key store or an external key store.
Use the custom-key-store-id to identify the key store. Use the new-custom-key-store-name parameter to specify the new friendly name.
To update the friendly name of an AWS CloudHSM key store, you must first disconnect the key store, such as by using the disconnect-custom-key-store command. You can update the friendly name of an external key store while it is connected or disconnected. To find the connection state of your custom key store, use the describe-custom-key-store command.
