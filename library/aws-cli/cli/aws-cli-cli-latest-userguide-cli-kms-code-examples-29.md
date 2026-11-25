---
title: "AWS KMS examples using AWS CLI: re-encrypt (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS KMS examples using AWS CLI: re-encrypt (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-28.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-30.md
---

# AWS KMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS KMS examples using AWS CLI: re-encrypt (cont. 2).

## re-encrypt (cont. 2)

Before running this command, replace the example key IDs with valid key identifiers from your AWS account.

```
aws kms re-encrypt \
    --ciphertext-blob {{fileb://ExampleEncryptedFile}} \
    --source-key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --destination-key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --query {{CiphertextBlob}} \
    --output {{text}} {{|}} {{base64}} --decode {{>}} {{ExampleReEncryptedFile}}
```
This command produces no output. The output from the re-encrypt command is base64-decoded and saved in a file.
For more information, see [AWS KMS cryptography essentials](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#symmetric-key-0ps) in the *AWS Key Management Service Developer Guide*.
Example 2: To re-encrypt an encrypted message under a different symmetric KMS key (Windows command prompt)
The following re-encrypt example is the same as the previous one except that it uses the certutil utility to Base64-decode the plaintext data. This procedure requires two commands, as shown in the following examples.
Before running this command, replace the example key ID with a valid key ID from your AWS account.

```
aws kms re-encrypt {{^}}
    --ciphertext-blob {{fileb://ExampleEncryptedFile}} {{^}}
    --source-key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} {{^}}
    --destination-key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} {{^}}
    --query {{CiphertextBlob}} {{^}}
    --output {{text}} {{>}} {{ExampleReEncryptedFile.base64}}
```
Then use the certutil utility.

```
certutil -decode ExamplePlaintextFile.base64 ExamplePlaintextFile
```
Output:

## re-encrypt (cont. 3)

```
Input Length = 18
Output Length = 12
CertUtil: -decode command completed successfully.
```
For more information, see [AWS KMS cryptography essentials](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#symmetric-key-0ps) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [ReEncrypt](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/re-encrypt.html) in *AWS CLI Command Reference*.

## retire-grant

<a name="kms_RetireGrant_cli_topic"></a>

The following code example shows how to use retire-grant.

AWS CLI
To retire a grant on a customer master key
The following retire-grant example deletes a grant from a KMS key.
The following example command specifies the grant-id and the key-id parameters. The value of the key-id parameter must be the key ARN of the KMS key.

```
aws kms retire-grant \
    --grant-id {{1234a2345b8a4e350500d432bccf8ecd6506710e1391880c4f7f7140160c9af3}} \
    --key-id {{arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output. To confirm that the grant was retired, use the list-grants command.
For more information, see [Retiring and revoking grants](https://docs.aws.amazon.com/kms/latest/developerguide/grant-delete.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [RetireGrant](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/retire-grant.html) in *AWS CLI Command Reference*.

## revoke-grant

<a name="kms_RevokeGrant_cli_topic"></a>

The following code example shows how to use revoke-grant.

AWS CLI
To revoke a grant on a customer master key
The following revoke-grant example deletes a grant from a KMS key. The following example command specifies the grant-id and the key-id parameters. The value of the key-id parameter can be the key ID or key ARN of the KMS key.

```
aws kms revoke-grant \
    --grant-id {{1234a2345b8a4e350500d432bccf8ecd6506710e1391880c4f7f7140160c9af3}} \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output. To confirm that the grant was revoked, use the list-grants command.
For more information, see [Retiring and revoking grants](https://docs.aws.amazon.com/kms/latest/developerguide/grant-delete.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [RevokeGrant](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/revoke-grant.html) in *AWS CLI Command Reference*.
