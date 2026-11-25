---
title: "AWS KMS examples using AWS CLI: update-custom-key-store (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS KMS examples using AWS CLI: update-custom-key-store (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-32.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-34.md
---

# AWS KMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS KMS examples using AWS CLI: update-custom-key-store (cont. 1).

## update-custom-key-store (cont. 1)

```
aws kms update-custom-key-store \
    --custom-key-store-id {{cks-1234567890abcdef0}} \
    --new-custom-key-store-name {{ExampleKeyStore}}
```
This command produces no output. To verify that the command worked, use a describe-custom-key-stores command.
For more information about updating an AWS CloudHSM key store, see [Editing AWS CloudHSM key store settings](https://docs.aws.amazon.com/kms/latest/developerguide/update-keystore.html) in the *AWS Key Management Service Developer Guide*.
For more information about updating an external key store, see [Editing external key store properties](https://docs.aws.amazon.com/kms/latest/developerguide/update-xks-keystore.html) in the *AWS Key Management Service Developer Guide*.
Example 2: To edit the kmsuser password of an AWS CloudHSM key store
The following update-custom-key-store example updates the value of the kmsuser password to the current password for the kmsuser in the CloudHSM cluster associated with the specified key store. This command doesn't change the kmsuser password it the cluster. It just tells AWS KMS the current password. If KMS doesn't have the current kmsuser password, it cannot connect to the AWS CloudHSM key store.
NOTE: Before updating an AWS CloudHSM key store, you must disconnect it. Use the disconnect-custom-key-store command. After the command completes, you can reconnect the AWS CloudHSM key store. Use the connect-custom-key-store command.

## update-custom-key-store (cont. 2)

```
aws kms update-custom-key-store \
    --custom-key-store-id {{cks-1234567890abcdef0}} \
    --key-store-password {{ExamplePassword}}
```
This command produces no output. To verify that the change was effective, use a describe-custom-key-stores command.
For more information about updating an AWS CloudHSM key store, see [Editing AWS CloudHSM key store settings](https://docs.aws.amazon.com/kms/latest/developerguide/update-keystore.html) in the *AWS Key Management Service Developer Guide*.
Example 3: To edit the AWS CloudHSM cluster of an AWS CloudHSM key store
The following update-custom-key-store example changes the AWS CloudHSM cluster that is associated with an AWS CloudHSM key store to a related cluster, such as a different backup of the same cluster.
NOTE: Before updating an AWS CloudHSM key store, you must disconnect it. Use the disconnect-custom-key-store command. After the command completes, you can reconnect the AWS CloudHSM key store. Use the connect-custom-key-store command.

## update-custom-key-store (cont. 3)

```
aws kms update-custom-key-store \
    --custom-key-store-id {{cks-1234567890abcdef0}} \
    --cloud-hsm-cluster-id {{cluster-1a23b4cdefg}}
```
This command produces no output. To verify that the change was effective, use a describe-custom-key-stores command.
For more information about updating an AWS CloudHSM key store, see [Editing AWS CloudHSM key store settings](https://docs.aws.amazon.com/kms/latest/developerguide/update-keystore.html) in the *AWS Key Management Service Developer Guide*.
Example 4: To edit the proxy authentication credential of an external key store
The following update-custom-key-store example updates the proxy authentication credential for your external key store. You must specify both the raw-secret-access-key and the access-key-id, even if you are changing only one of the values. You can use this feature to fix an invalid credential or to change the credential when the external key store proxy rotates it.
Establish the proxy authentication credential for AWS KMS on your external key store. Then use this command to provide the credential to AWS KMS. AWS KMS uses this credential to sign its requests to your external key store proxy.
You can update the proxy authentication credential while the external key store is connected or disconnected. To find the connection state of your custom key store, use the describe-custom-key-store command.
