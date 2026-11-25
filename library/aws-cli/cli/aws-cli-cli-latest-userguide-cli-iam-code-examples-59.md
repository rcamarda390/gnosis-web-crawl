---
title: "IAM examples using AWS CLI: update-ssh-public-key"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: update-ssh-public-key."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-58.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-60.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: update-ssh-public-key.

## update-ssh-public-key

<a name="iam_UpdateSshPublicKey_cli_topic"></a>

The following code example shows how to use update-ssh-public-key.

AWS CLI
To change the status of an SSH public key
The following update-ssh-public-key example changes the status of the specified public key to Inactive.

```
aws iam update-ssh-public-key \
    --user-name {{sofia}} \
    --ssh-public-key-id {{APKA1234567890EXAMPLE}} \
    --status {{Inactive}}
```
This command produces no output.
For more information, see [Use SSH keys and SSH with CodeCommit](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_ssh-keys.html#ssh-keys-code-commit) in the *AWS IAM User Guide*.
+  For API details, see [UpdateSshPublicKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-ssh-public-key.html) in *AWS CLI Command Reference*.

## update-user

<a name="iam_UpdateUser_cli_topic"></a>

The following code example shows how to use update-user.

AWS CLI
To change an IAM user's name
The following update-user example changes the name of the IAM user Bob to Robert.

```
aws iam update-user \
    --user-name {{Bob}} \
    --new-user-name {{Robert}}
```
This command produces no output.
For more information, see [Renaming an IAM user group](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_rename.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-user.html) in *AWS CLI Command Reference*.

## upload-server-certificate

<a name="iam_UploadServerCertificate_cli_topic"></a>

The following code example shows how to use upload-server-certificate.

AWS CLI
To upload a server certificate to your AWS account
The following upload-server-certificate example uploads a server certificate to your AWS account. In this example, the certificate is in the file public_key_cert_file.pem, the associated private key is in the file my_private_key.pem, and the certificate chain provided by the certificate authority (CA) is in the my_certificate_chain_file.pem file. When the file has finished uploading, it is available under the name *myServerCertificate*. Parameters that begin with file:// tell the command to read the contents of the file and use that as the parameter value instead of the file name itself.

```
aws iam upload-server-certificate \
    --server-certificate-name {{myServerCertificate}} \
    --certificate-body {{file://public_key_cert_file.pem}} \
    --private-key {{file://my_private_key.pem}} \
    --certificate-chain {{file://my_certificate_chain_file.pem}}
```
Contents of public_key_cert_file.pem:

```
-----BEGIN CERTIFICATE-----
MIIDXTCCAkWgAwIBAgIJAEXAMPLE...
-----END CERTIFICATE-----
```
Contents of my_private_key.pem:

```
-----BEGIN PRIVATE KEY-----
MIIEvQIBADANBgkqhkiG9w0BAQEFAAEXAMPLE...
-----END PRIVATE KEY-----
```
Contents of my_certificate_chain_file.pem:

```
-----BEGIN CERTIFICATE-----
MIIEkjCCA3qgAwIBAgIQEXAMPLE...
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
MIIDSjCCAjKgAwIBAgIQEXAMPLE...
-----END CERTIFICATE-----
```
Output:

## upload-server-certificate (cont. 1)

```
{
    "ServerCertificateMetadata": {
        "Path": "/",
        "ServerCertificateName": "myServerCertificate",
        "ServerCertificateId": "ASCAEXAMPLE123EXAMPLE",
        "Arn": "arn:aws:iam::1234567989012:server-certificate/myServerCertificate",
        "UploadDate": "2019-04-22T21:13:44+00:00",
        "Expiration": "2019-10-15T22:23:16+00:00"
    }
}
```
For more information, see [Manage server certificates in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the *AWS IAM User Guide*.
+  For API details, see [UploadServerCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/upload-server-certificate.html) in *AWS CLI Command Reference*.
