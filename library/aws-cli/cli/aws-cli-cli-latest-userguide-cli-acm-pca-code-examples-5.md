---
title: "AWS Private CA examples using AWS CLI: import-certificate-authority-certificate"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm-pca_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Private CA examples using AWS CLI: import-certificate-authority-certificate."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-pca-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-pca-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-pca-code-examples-6.md
---

# AWS Private CA examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm-pca_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Private CA examples using AWS CLI: import-certificate-authority-certificate.

## import-certificate-authority-certificate

<a name="acm-pca_ImportCertificateAuthorityCertificate_cli_topic"></a>

The following code example shows how to use import-certificate-authority-certificate.

AWS CLI
To import your certificate authority certificate into ACM PCA
The following import-certificate-authority-certificate example imports the signed private CA certificate for the CA specified by the ARN into ACM PCA.

```
aws acm-pca import-certificate-authority-certificate \
    --certificate-authority-arn {{arn:aws:acm-pca:us-west-2:123456789012:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --certificate fileb://C:\ca_cert.pem \
    --certificate-chain fileb://C:\ca_cert_chain.pem
```
This command produces no output.
For more information, see [Installing the CA certificate](https://docs.aws.amazon.com/privateca/latest/userguide/PCACertInstall.html) in the *AWS Private Certificate Authority User Guide*.
+  For API details, see [ImportCertificateAuthorityCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm-pca/import-certificate-authority-certificate.html) in *AWS CLI Command Reference*.

## issue-certificate

<a name="acm-pca_IssueCertificate_cli_topic"></a>

The following code example shows how to use issue-certificate.

AWS CLI
To issue a private certificate
The following issue-certificate example uses the private CA specified by the ARN to issue a private certificate.

```
aws acm-pca issue-certificate \
    --certificate-authority-arn {{arn:aws:acm-pca:us-west-2:123456789012:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --csr fileb://C:\cert_1.csr \
    --signing-algorithm {{"SHA256WITHRSA"}} \
    --validity Value=365,Type="DAYS" \
    --idempotency-token {{1234}}
```
Output:

```
{
    "CertificateArn": "arn:aws:acm-pca:us-west-2:123456789012:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/certificate/6707447683a9b7f4055627ffd55cebcc"
}
```
For more information, see [Issue private end-entity certificates](https://docs.aws.amazon.com/privateca/latest/userguide/PcaIssueCert.html) in the *AWS Private Certificate Authority User Guide*.
+  For API details, see [IssueCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm-pca/issue-certificate.html) in *AWS CLI Command Reference*.

## list-certificate-authorities

<a name="acm-pca_ListCertificateAuthorities_cli_topic"></a>

The following code example shows how to use list-certificate-authorities.

AWS CLI
To list your private certificate authorities
The following list-certificate-authorities example lists information about all of the private CAs in your account.

```
aws acm-pca list-certificate-authorities \
    --max-results {{10}}
```
Output:
