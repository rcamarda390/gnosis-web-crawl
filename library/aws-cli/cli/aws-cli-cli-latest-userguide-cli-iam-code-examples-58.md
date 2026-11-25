---
title: "IAM examples using AWS CLI: update-server-certificate"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: update-server-certificate."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-57.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-59.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: update-server-certificate.

## update-server-certificate

<a name="iam_UpdateServerCertificate_cli_topic"></a>

The following code example shows how to use update-server-certificate.

AWS CLI
To change the path or name of a server certificate in your AWS account
The following update-server-certificate example changes the name of the certificate from myServerCertificate to myUpdatedServerCertificate. It also changes the path to /cloudfront/ so that it can be accessed by the Amazon CloudFront service. You can see the results of the update by running the list-server-certificates command.

```
aws iam update-server-certificate \
    --server-certificate-name {{myServerCertificate}} \
    --new-server-certificate-name {{myUpdatedServerCertificate}} \
    --new-path {{/cloudfront/}}
```
This command produces no output.
For more information, see [Managing server certificates in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html) in the *AWS IAM User Guide*.
+  For API details, see [UpdateServerCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-server-certificate.html) in *AWS CLI Command Reference*.

## update-service-specific-credential

<a name="iam_UpdateServiceSpecificCredential_cli_topic"></a>

The following code example shows how to use update-service-specific-credential.

AWS CLI
Example 1: To update the status of the requesting user's service-specific credential
The following update-service-specific-credential example changes the status for the specified credential for the user making the request to Inactive.

```
aws iam update-service-specific-credential \
    --service-specific-credential-id {{ACCAEXAMPLE123EXAMPLE}} \
    --status {{Inactive}}
```
This command produces no output.
Example 2: To update the status of a specified user's service-specific credential
The following update-service-specific-credential example changes the status for the credential of the specified user to Inactive.

```
aws iam update-service-specific-credential \
    --user-name {{sofia}} \
    --service-specific-credential-id {{ACCAEXAMPLE123EXAMPLE}} \
    --status {{Inactive}}
```
This command produces no output.
For more information, see [Setup for HTTPS users using Git credentials](https://docs.aws.amazon.com/codecommit/latest/userguide/setting-up-gc.html#setting-up-gc-iam) in the *AWS CodeCommit User Guide*.
+  For API details, see [UpdateServiceSpecificCredential](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-service-specific-credential.html) in *AWS CLI Command Reference*.

## update-signing-certificate

<a name="iam_UpdateSigningCertificate_cli_topic"></a>

The following code example shows how to use update-signing-certificate.

AWS CLI
To activate or deactivate a signing certificate for an IAM user
The following update-signing-certificate example deactivates the specified signing certificate for the IAM user named Bob.

```
aws iam update-signing-certificate \
    --certificate-id {{TA7SMP42TDN5Z26OBPJE7EXAMPLE}} \
    --status {{Inactive}} \
    --user-name {{Bob}}
```
This command produces no output.
To get the ID for a signing certificate, use the list-signing-certificates command.
For more information, see [Manage signing certificates](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/set-up-ami-tools.html#ami-tools-managing-certs) in the *Amazon EC2 User Guide*.
+  For API details, see [UpdateSigningCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/update-signing-certificate.html) in *AWS CLI Command Reference*.
