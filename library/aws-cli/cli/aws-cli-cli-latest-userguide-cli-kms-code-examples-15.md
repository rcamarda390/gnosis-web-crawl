---
title: "AWS KMS examples using AWS CLI: enable-key"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS KMS examples using AWS CLI: enable-key."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-16.md
---

# AWS KMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS KMS examples using AWS CLI: enable-key.

## enable-key

<a name="kms_EnableKey_cli_topic"></a>

The following code example shows how to use enable-key.

AWS CLI
To enable a KMS key
The following enable-key example enables a customer managed key. You can use a command like this one to enable a KMS key that you temporarily disabled by using the disable-key command. You can also use it to enable a KMS key that is disabled because it was scheduled for deletion and the deletion was canceled.
To specify the KMS key, use the key-id parameter. This example uses an key ID value, but you can use a key ID or key ARN value in this command.
Before running this command, replace the example key ID with a valid one.

```
aws kms enable-key \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output. To verify that the KMS key is enabled, use the describe-key command. See the values of the KeyState and Enabled fields in the describe-key output.
For more information, see [Enabling and Disabling Keys](https://docs.aws.amazon.com/kms/latest/developerguide/enabling-keys.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [EnableKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/enable-key.html) in *AWS CLI Command Reference*.

## encrypt

<a name="kms_Encrypt_cli_topic"></a>

The following code example shows how to use encrypt.

AWS CLI
Example 1: To encrypt the contents of a file (Linux and macOS)
The following encrypt example demonstrates the recommended way to encrypt data with the AWS CLI.

## encrypt (cont. 1)

```
aws kms encrypt \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --plaintext {{fileb://ExamplePlaintextFile}} \
    --output {{text}} \
    --query {{CiphertextBlob}} {{|}} {{base64}} --decode {{>}} {{ExampleEncryptedFile}}
```
The command does several things:
Uses the --plaintext parameter to indicate the data to encrypt. This parameter value must be base64-encoded.The value of the plaintext parameter must be base64-encoded, or you must use the fileb:// prefix, which tells the AWS CLI to read binary data from the file.If the file is not in the current directory, type the full path to file. For example: fileb:///var/tmp/ExamplePlaintextFile or fileb://C:\Temp\ExamplePlaintextFile. For more information about reading AWS CLI parameter values from a file, see [Loading Parameters from a File](https://docs.aws.amazon.com/cli/latest/userguide/cli-using-param.html) in the *AWS Command Line Interface User Guide*.Uses the --output and --query parameters to control the command's output.These parameters extract the encrypted data, called the *ciphertext*, from the command's output.For more information about controlling output, see [Controlling Command Output](https://docs.aws.amazon.com/cli/latest/userguide/controlling-output.html) in the *AWS Command Line Interface User Guide*.Uses the base64 utility to decode the extracted output into binary data.The ciphertext that is returned by a successful encrypt command is base64-encoded text. You must decode this text before you can use the AWS CLI to decrypt it.Saves the binary ciphertext to a file.The final part of the command (> ExampleEncryptedFile) saves the binary ciphertext to a file to make decryption easier. For an example command that uses the AWS CLI to decrypt data, see the decrypt examples.
This command produces no output.
Example 2: To encrypt the contents of a file (Windows)
