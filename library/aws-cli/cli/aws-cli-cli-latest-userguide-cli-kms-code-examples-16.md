---
title: "AWS KMS examples using AWS CLI: encrypt (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS KMS examples using AWS CLI: encrypt (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-17.md
---

# AWS KMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS KMS examples using AWS CLI: encrypt (cont. 2).

## encrypt (cont. 2)

The following encrypt example is the same as the previous one, except that it uses the certutil tool instead of base64. This procedure requires two commands, as shown in the following example.

```
aws kms encrypt {{^}}
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} {{^}}
    --plaintext {{fileb://ExamplePlaintextFile}} {{^}}
    --output {{text}} {{^}}
    --query {{CiphertextBlob}} {{>}} C:\Temp\ExampleEncryptedFile.base64
```
This command produces no output. The base64-encoded ciphertext is saved to C:\Temp\ExampleEncryptedFile.base64.
Run the certutil command.

```
certutil -decode C:\Temp\ExampleEncryptedFile.base64 C:\Temp\ExampleEncryptedFile
```
The ciphertext is saved to C:\Temp\ExampleEncryptedFile.
Example 3: To encrypt the contents of a file with an asymmetric KMS key
The following encrypt example shows how to encrypt plaintext with an asymmetric KMS key. The --encryption-algorithm parameter is required. As in all encrypt CLI commands, the plaintext parameter must be base64-encoded, or you must use the fileb:// prefix, which tells the AWS CLI to read binary data from the file.

```
aws kms encrypt \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --encryption-algorithm {{RSAES_OAEP_SHA_256}} \
    --plaintext {{fileb://ExamplePlaintextFile}} \
    --output {{text}} \
    --query {{CiphertextBlob}} {{|}} {{base64}} --decode {{>}} {{ExampleEncryptedFile}}
```
This command produces no output.
+  For API details, see [Encrypt](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/encrypt.html) in *AWS CLI Command Reference*.

## generate-data-key-pair-without-plaintext

<a name="kms_GenerateDataKeyPairWithoutPlaintext_cli_topic"></a>

The following code example shows how to use generate-data-key-pair-without-plaintext.

AWS CLI
To generate an ECC NIST P384 asymmetric data key pair
The following generate-data-key-pair-without-plaintext example requests an ECC NIST P384 key pair for use outside of AWS.
The command returns a plaintext public key and a copy of the private key encrypted under the specified KMS key. It does not return a plaintext private key. You can safely store the encrypted private key with the encrypted data, and call AWS KMS to decrypt the private key when you need to use it.
To request an ECC NIST P384 asymmetric data key pair, use the key-pair-spec parameter with a value of ECC_NIST_P384.
The KMS key you specify must be a symmetric encryption KMS key, that is, a KMS key with a KeySpec value of SYMMETRIC_DEFAULT.
NOTE: The values in the output of this example are truncated for display.

```
aws kms generate-data-key-pair-without-plaintext \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --key-pair-spec {{ECC_NIST_P384}}
```
Output:

## generate-data-key-pair-without-plaintext (cont. 1)

```
{
    "PrivateKeyCiphertextBlob": "AQIDAHi6LtupRpdKl2aJTzkK6FbhOtQkMlQJJH3PdtHvS/y+hAFFxmiD134doUDzMGmfCEtcAAAHaTCCB2UGCSqGSIb3DQEHBqCCB1...",
    "PublicKey": "MIIBojANBgkqhkiG9w0BAQEFAAOCAY8AMIIBigKCAYEA3A3eGMyPrvSn7+LdlJE1oUoQV5HpEuHAVbdOyND+NmYDH/mL1OSIEuLrcdZ5hrMH4pk83r40l...",
    "KeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "KeyMaterialId": "0b7fd7ddbac6eef27907413567cad8c810e2883dc8a7534067a82ee1142fc1e6",
    "KeyPairSpec": "ECC_NIST_P384"
}
```
The PublicKey and PrivateKeyCiphertextBlob are returned in base64-encoded format.
For more information, see [Data key pairs](https://docs.aws.amazon.com/kms/latest/developerguide/data-key-pairs.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [GenerateDataKeyPairWithoutPlaintext](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/generate-data-key-pair-without-plaintext.html) in *AWS CLI Command Reference*.
