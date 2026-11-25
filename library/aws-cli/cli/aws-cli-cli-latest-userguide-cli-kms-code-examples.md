---
title: "AWS KMS examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS KMS examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-2.md
---

# AWS KMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS KMS examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS KMS.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## cancel-key-deletion

<a name="kms_CancelKeyDeletion_cli_topic"></a>

The following code example shows how to use cancel-key-deletion.

AWS CLI
To cancel the scheduled deletion of a customer managed KMS key
The following cancel-key-deletion example cancels the scheduled deletion of a customer managed KMS key.

```
aws kms cancel-key-deletion \
    --key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "KeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
When the cancel-key-deletion command succeeds, the scheduled deletion is canceled. However, the key state of the KMS key is Disabled, so you can't use the KMS key in cryptographic operations. To restore its functionality, use the enable-key command .
For more information, see [Scheduling and canceling key deletion](https://docs.aws.amazon.com/kms/latest/developerguide/deleting-keys-scheduling-key-deletion.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [CancelKeyDeletion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/cancel-key-deletion.html) in *AWS CLI Command Reference*.

## connect-custom-key-store

<a name="kms_ConnectCustomKeyStore_cli_topic"></a>

The following code example shows how to use connect-custom-key-store.

AWS CLI
To connect a custom key store
The following connect-custom-key-store example reconnects the specified custom key store. You can use a command like this one to connect a custom key store for the first time or to reconnect a key store that was disconnected.
You can use this command to connect an AWS CloudHSM key store or an external key store.

```
aws kms connect-custom-key-store \
    --custom-key-store-id {{cks-1234567890abcdef0}}
```
This command produces no output. To verify that the command was effective, use the describe-custom-key-stores command.
For information about connecting an AWS CloudHSM key store, see [Connecting and disconnecting an AWS CloudHSM key store](https://docs.aws.amazon.com/kms/latest/developerguide/disconnect-keystore.html) in the *AWS Key Management Service Developer Guide*.
For information about connecting an external key store, see [Connecting and disconnecting an external key store](https://docs.aws.amazon.com/kms/latest/developerguide/xks-connect-disconnect.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [ConnectCustomKeyStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/connect-custom-key-store.html) in *AWS CLI Command Reference*.

## create-alias

<a name="kms_CreateAlias_cli_topic"></a>

The following code example shows how to use create-alias.

AWS CLI
To create an alias for a KMS key
The following create-alias example creates an alias named example-alias for the KMS key identified by key ID a1b2c3d4-5678-90ab-cdef-EXAMPLE11111.
Alias names must begin with alias/. Do not use alias names that begin with alias/aws; these are reserved for use by AWS.

```
aws kms create-alias \
    --alias-name {{alias/example-alias}} \
    --target-key-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output. To see the new alias, use the list-aliases command.
For more information, see [Using aliases](https://docs.aws.amazon.com/kms/latest/developerguide/kms-alias.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [CreateAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/create-alias.html) in *AWS CLI Command Reference*.
