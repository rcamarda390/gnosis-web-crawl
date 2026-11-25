---
title: "AWS KMS examples using AWS CLI: update-key-description (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS KMS examples using AWS CLI: update-key-description (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-34.md
---

# AWS KMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS KMS examples using AWS CLI: update-key-description (cont. 1).

## update-key-description (cont. 1)

```
aws kms update-key-description \
    --key-id a1b2c3d4-5678-90ab-cdef-EXAMPLE22222 \
    --description ''
```
This command produces no output. To view the description of a KMS key, use the describe-key command.
For more information, see [Access and list KMS key details](https://docs.aws.amazon.com/kms/latest/developerguide/finding-keys.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [UpdateKeyDescription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/update-key-description.html) in *AWS CLI Command Reference*.

## verify-mac

<a name="kms_VerifyMac_cli_topic"></a>

The following code example shows how to use verify-mac.

AWS CLI
Example 1: To verify an HMAC
The following verify-mac example verifies an HMAC for a particular message, HMAC KMS keys, and MAC algorithm. A value of 'true' in the MacValid value in the response indicates that the HMAC is valid.
In AWS CLI v2, the value of the message parameter must be Base64-encoded. Or, you can save the message in a file and use the fileb:// prefix, which tells the AWS CLI to read binary data from the file.
The MAC that you specify cannot be base64-encoded. For help decoding the MAC that the generate-mac command returns, see the generate-mac command examples.
Before running this command, replace the example key ID with a valid key ID from your AWS account. The key ID must represent a HMAC KMS key with a key usage of GENERATE_VERIFY_MAC.

```
msg=(echo 'Hello World' | base64)

aws kms verify-mac \
    --key-id a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 \
    --message fileb://Message \
    --mac-algorithm HMAC_SHA_384 \
    --mac fileb://ExampleMac
```
Output:

```
{
    "KeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "MacValid": true,
    "MacAlgorithm": "HMAC_SHA_384"
}
```
For more information about using HMAC KMS keys in AWS KMS, see [HMAC keys in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/hmac.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [VerifyMac](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/verify-mac.html) in *AWS CLI Command Reference*.

## verify

<a name="kms_Verify_cli_topic"></a>

The following code example shows how to use verify.

AWS CLI
To verify a digital signature
The following verify example verifies a cryptographic signature for a short, Base64-encoded message. The key ID, message, message type, and signing algorithm must be same ones that were used to sign the message.
In AWS CLI v2, the value of the message parameter must be Base64-encoded. Or, you can save the message in a file and use the fileb:// prefix, which tells the AWS CLI to read binary data from the file.
The signature that you specify cannot be base64-encoded. For help decoding the signature that the sign command returns, see the sign command examples.
The output of the command includes a Boolean SignatureValid field that indicates that the signature was verified. If the signature validation fails, the verify command fails, too.
Before running this command, replace the example key ID with a valid key ID from your AWS account.

```
aws kms verify \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --message {{fileb://EncodedMessage}} \
    --message-type {{RAW}} \
    --signing-algorithm {{RSASSA_PKCS1_V1_5_SHA_256}} \
    --signature {{fileb://ExampleSignature}}
```
Output:

```
{
    "KeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "SignatureValid": true,
    "SigningAlgorithm": "RSASSA_PKCS1_V1_5_SHA_256"
}
```
For more information about using asymmetric KMS keys in AWS KMS, see [Using asymmetric keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [Verify](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/verify.html) in *AWS CLI Command Reference*.
