---
title: "AWS KMS examples using AWS CLI: decrypt (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS KMS examples using AWS CLI: decrypt (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-9.md
---

# AWS KMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS KMS examples using AWS CLI: decrypt (cont. 1).

## decrypt (cont. 1)

```
aws kms decrypt \
    --ciphertext-blob {{fileb://ExampleEncryptedFile}} \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --output {{text}} \
    --query {{Plaintext}} {{|}} {{base64}} --decode {{>}} {{ExamplePlaintextFile}}
```
This command produces no output. The output from the decrypt command is base64-decoded and saved in a file.
For more information, see [AWS KMS cryptography essentials](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#symmetric-key-0ps) in the *AWS Key Management Service Developer Guide*.
Example 2: To decrypt an encrypted message with a symmetric KMS key (Windows command prompt)
The following decrypt example is the same as the previous one except that it uses the certutil utility to Base64-decode the plaintext data. This procedure requires two commands, as shown in the following examples.
Before running this command, replace the example key ID with a valid key ID from your AWS account.

```
aws kms decrypt {{^}}
    --ciphertext-blob {{fileb://ExampleEncryptedFile}} {{^}}
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} {{^}}
    --output {{text}} {{^}}
    --query {{Plaintext}} {{>}} {{ExamplePlaintextFile.base64}}
```
Run the certutil command.

```
certutil -decode ExamplePlaintextFile.base64 ExamplePlaintextFile
```
Output:

## decrypt (cont. 2)

```
Input Length = 18
Output Length = 12
CertUtil: -decode command completed successfully.
```
For more information, see [AWS KMS cryptography essentials](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#symmetric-key-0ps) in the *AWS Key Management Service Developer Guide*.
Example 3: To decrypt an encrypted message with an asymmetric KMS key (Linux and macOS)
The following decrypt example shows how to decrypt data encrypted under an RSA asymmetric KMS key.
When using an asymmetric KMS key, the encryption-algorithm parameter, which specifies the algorithm used to encrypt the plaintext, is required.
Before running this command, replace the example key ID with a valid key ID from your AWS account.

```
aws kms decrypt \
    --ciphertext-blob {{fileb://ExampleEncryptedFile}} \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --encryption-algorithm {{RSAES_OAEP_SHA_256}} \
    --output {{text}} \
    --query {{Plaintext}} {{|}} {{base64}} --decode {{>}} {{ExamplePlaintextFile}}
```
This command produces no output. The output from the decrypt command is base64-decoded and saved in a file.
For more information, see [Asymmetric keys in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [Decrypt](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/decrypt.html) in *AWS CLI Command Reference*.

## delete-alias

<a name="kms_DeleteAlias_cli_topic"></a>

The following code example shows how to use delete-alias.

AWS CLI
To delete an AWS KMS alias
The following delete-alias example deletes the alias alias/example-alias. The alias name must begin with alias/.

```
aws kms delete-alias \
    --alias-name {{alias/example-alias}}
```
This command produces no output. To find the alias, use the list-aliases command.
For more information, see [Deleting an alias](https://docs.aws.amazon.com/kms/latest/developerguide/alias-delete.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [DeleteAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/delete-alias.html) in *AWS CLI Command Reference*.
