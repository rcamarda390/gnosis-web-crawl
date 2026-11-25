---
title: "AWS KMS examples using AWS CLI: update-custom-key-store (cont. 4)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS KMS examples using AWS CLI: update-custom-key-store (cont. 4)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-33.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kms-code-examples-35.md
---

# AWS KMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kms_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS KMS examples using AWS CLI: update-custom-key-store (cont. 4).

## update-custom-key-store (cont. 4)

```
aws kms update-custom-key-store \
    --custom-key-store-id {{cks-1234567890abcdef0}} \
    --xks-proxy-authentication-credential {{"AccessKeyId=ABCDE12345670EXAMPLE, RawSecretAccessKey=DXjSUawnel2fr6SKC7G25CNxTyWKE5PF9XX6H/u9pSo="}}
```
This command produces no output. To verify that the change was effective, use a describe-custom-key-stores command.
For more information about updating an external key store, see [Editing external key store properties](https://docs.aws.amazon.com/kms/latest/developerguide/update-xks-keystore.html) in the *AWS Key Management Service Developer Guide*.
Example 5: To edit the proxy connectivity of an external key store
The following update-custom-key-store example changes the external key store proxy connectivity option from public endpoint connectivity to VPC endpoint service connectivity. In addition to changing the xks-proxy-connectivity value, you must change the xks-proxy-uri-endpoint value to reflect the private DNS name associated with the VPC endpoint service. You must also add an xks-proxy-vpc-endpoint-service-name value.
NOTE: Before updating the proxy connectivity of an external store, you must disconnect it. Use the disconnect-custom-key-store command. After the command completes, you can reconnect the external key store by using the connect-custom-key-store command.

## update-custom-key-store (cont. 5)

```
aws kms update-custom-key-store \
    --custom-key-store-id {{cks-1234567890abcdef0}} \
    --xks-proxy-connectivity {{VPC_ENDPOINT_SERVICE}} \
    --xks-proxy-uri-endpoint {{"https://myproxy-private.xks.example.com"}} \
    --xks-proxy-vpc-endpoint-service-name {{"com.amazonaws.vpce.us-west-2.vpce-svc-example"}}
```
This command produces no output. To verify that the change was effective, use a describe-custom-key-stores command.
For more information about updating an external key store, see [Editing external key store properties](https://docs.aws.amazon.com/kms/latest/developerguide/update-xks-keystore.html) in the *AWS Key Management Service Developer Guide*.
+  For API details, see [UpdateCustomKeyStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kms/update-custom-key-store.html) in *AWS CLI Command Reference*.

## update-key-description

<a name="kms_UpdateKeyDescription_cli_topic"></a>

The following code example shows how to use update-key-description.

AWS CLI
Example 1: To add or change a description to a customer managed KMS key
The following update-key-description example adds a description to a customer managed KMS key. You can use the same command to change an existing description.
The --key-id parameter identifies the KMS key in the command. This example uses a key ARN value, but you can use either the key ID or the key ARN of the KMS key.The --description parameter specifies the new description. The value of this parameter replaces the current description of the KMS key, if any.

```
aws kms update-key-description \
    --key-id arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 \
    --description "IT Department test key"
```
This command produces no output. To view the description of a KMS key, use the describe-key command.
For more information, see [Access and list KMS key details](https://docs.aws.amazon.com/kms/latest/developerguide/finding-keys.html) in the *AWS Key Management Service Developer Guide*.
Example 2: To delete the description of a customer managed KMS key
The following update-key-description example deletes the description to a customer managed KMS key.
The --key-id parameter identifies the KMS key in the command. This example uses a key ID value, but you can use either the key ID or the key ARN of the KMS key.The --description parameter with an empty string value ('') deletes the existing description.
