---
title: "AWS KMS examples using AWS CLI: create-custom-key-store (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS KMS examples using AWS CLI: create-custom-key-store (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-4.md
---

# AWS KMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS KMS examples using AWS CLI: create-custom-key-store (cont. 2).

## create-custom-key-store (cont. 2)

```
{
    "CustomKeyStoreId": "cks-3234567890abcdef0"
}
```
For more information, see [Create an external key store](https://docs.aws.amazon.com/kms/latest/developerguide/create-xks-keystore.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [CreateCustomKeyStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/create-custom-key-store.html) in *AWS CLI Command Reference*.

## create-grant

<a name="kms_CreateGrant_cli_topic"></a>

The following code example shows how to use create-grant.

AWS CLI
To create a grant
The following create-grant example creates a grant that allows the exampleUser user to use the decrypt command on the a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 example KMS key. The retiring principal is the adminRole role. The grant uses the EncryptionContextSubset grant constraint to allow this permission only when the encryption context in the decrypt request includes the "Department": "IT" key-value pair.

```
aws kms create-grant \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --grantee-principal {{arn:aws:iam::123456789012:user/exampleUser}} \
    --operations {{Decrypt}} \
    --constraints {{EncryptionContextSubset={Department=IT}}} \
    --retiring-principal {{arn:aws:iam::123456789012:role/adminRole}}
```
Output:

```
{
    "GrantId": "1a2b3c4d2f5e69f440bae30eaec9570bb1fb7358824f9ddfa1aa5a0dab1a59b2",
    "GrantToken": "<grant token here>"
}
```
To view detailed information about the grant, use the list-grants command.
For more information, see [Grants in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [CreateGrant](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/create-grant.html) in *AWS CLI Command Reference*.

## create-key

<a name="kms_CreateKey_cli_topic"></a>

The following code example shows how to use create-key.

AWS CLI
Example 1: To create a customer managed KMS key in AWS KMS
The following create-key example creates a symmetric encryption KMS key.
To create the basic KMS key, a symmetric encryption key, you do not need to specify any parameters. The default values for those parameters create a symmetric encryption key.
Because this command doesn't specify a key policy, the KMS key gets the [default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html) for programmatically created KMS keys. To view the key policy, use the get-key-policy command. To change the key policy, use the put-key-policy command.

```
aws kms create-key
```
The create-key command returns the key metadata, including the key ID and ARN of the new KMS key. You can use these values to identify the KMS key in other AWS KMS operations. The output does not include the tags. To view the tags for a KMS key, use the list-resource-tags command.
Output:
