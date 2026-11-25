---
title: "IAM examples using AWS CLI: delete-service-specific-credential"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: delete-service-specific-credential."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-17.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: delete-service-specific-credential.

## delete-service-specific-credential

<a name="iam_DeleteServiceSpecificCredential_cli_topic"></a>

The following code example shows how to use delete-service-specific-credential.

AWS CLI
Example 1: To delete a service-specific credential for the requesting user
The following delete-service-specific-credential example deletes the specified service-specific credential for the user making the request. The service-specific-credential-id is provided when you create the credential and you can retrieve it by using the list-service-specific-credentials command.

```
aws iam delete-service-specific-credential \
    --service-specific-credential-id {{ACCAEXAMPLE123EXAMPLE}}
```
This command produces no output.
Example 2: To delete a service-specific credential for a specified user
The following delete-service-specific-credential example deletes the specified service-specific credential for the specified user. The service-specific-credential-id is provided when you create the credential and you can retrieve it by using the list-service-specific-credentials command.

```
aws iam delete-service-specific-credential \
    --user-name {{sofia}} \
    --service-specific-credential-id {{ACCAEXAMPLE123EXAMPLE}}
```
This command produces no output.
For more information, see [Create Git credentials for HTTPS connections to CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-gc.html#setting-up-gc-iam) in the *AWS CodeCommit User Guide*.
+  For API details, see [DeleteServiceSpecificCredential](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-service-specific-credential.html) in *AWS CLI Command Reference*.

## delete-signing-certificate

<a name="iam_DeleteSigningCertificate_cli_topic"></a>

The following code example shows how to use delete-signing-certificate.

AWS CLI
To delete a signing certificate for an IAM user
The following delete-signing-certificate example deletes the specified signing certificate for the IAM user named Bob.

```
aws iam delete-signing-certificate \
    --user-name {{Bob}} \
    --certificate-id {{TA7SMP42TDN5Z26OBPJE7EXAMPLE}}
```
This command produces no output.
To get the ID for a signing certificate, use the list-signing-certificates command.
For more information, see [Manage signing certificates](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/set-up-ami-tools.html#ami-tools-managing-certs) in the *Amazon EC2 User Guide*.
+  For API details, see [DeleteSigningCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-signing-certificate.html) in *AWS CLI Command Reference*.

## delete-ssh-public-key

<a name="iam_DeleteSshPublicKey_cli_topic"></a>

The following code example shows how to use delete-ssh-public-key.

AWS CLI
To delete an SSH public keys attached to an IAM user
The following delete-ssh-public-key example deletes the specified SSH public key attached to the IAM user sofia.

```
aws iam delete-ssh-public-key \
    --user-name {{sofia}} \
    --ssh-public-key-id {{APKA123456789EXAMPLE}}
```
This command produces no output.
For more information, see [Use SSH keys and SSH with CodeCommit](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_ssh-keys.html#ssh-keys-code-commit) in the *AWS IAM User Guide*.
+  For API details, see [DeleteSshPublicKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-ssh-public-key.html) in *AWS CLI Command Reference*.
