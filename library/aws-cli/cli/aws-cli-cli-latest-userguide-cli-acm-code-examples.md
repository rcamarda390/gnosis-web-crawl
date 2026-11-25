---
title: "ACM examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ACM examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples-2.md
---

# ACM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ACM examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with ACM.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-tags-to-certificate

<a name="acm_AddTagsToCertificate_cli_topic"></a>

The following code example shows how to use add-tags-to-certificate.

AWS CLI
To add tags to an existing ACM Certificate
The following add-tags-to-certificate example adds two tags to the specified certificate. Use a space to separate multiple tags.

```
aws acm add-tags-to-certificate \
    --certificate-arn {{arn:aws:acm:region:account:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tags {{Key=Admin,Value=Alice}} {{Key=Purpose,Value=Website}}
```
This command produces no output.
For more information, see [Tag AWS Certificate Manager resources](https://docs.aws.amazon.com/acm/latest/userguide/tags.html) in the *AWS Certificate Manager User Guide*.
+  For API details, see [AddTagsToCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm/add-tags-to-certificate.html) in *AWS CLI Command Reference*.

## delete-certificate

<a name="acm_DeleteCertificate_cli_topic"></a>

The following code example shows how to use delete-certificate.

AWS CLI
To delete an ACM certificate from your account
The following delete-certificate example deletes the certificate with the specified ARN.

```
aws acm delete-certificate \
    --certificate-arn {{arn:aws:acm:region:account:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Delete certificates managed by AWS Certificate Manager](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-delete.html) in the *AWS Certificate Manager User Guide*.
+  For API details, see [DeleteCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm/delete-certificate.html) in *AWS CLI Command Reference*.

## describe-certificate

<a name="acm_DescribeCertificate_cli_topic"></a>

The following code example shows how to use describe-certificate.

AWS CLI
To retrieve the fields contained in an ACM certificate
The following describe-certificate example retrieves all of the fields for the certificate with the specified ARN.

```
aws acm describe-certificate \
    --certificate-arn {{arn:aws:acm:region:account:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:
