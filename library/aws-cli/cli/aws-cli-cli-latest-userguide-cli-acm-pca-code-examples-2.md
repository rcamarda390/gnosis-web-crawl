---
title: "AWS Private CA examples using AWS CLI: delete-certificate-authority"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm-pca_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Private CA examples using AWS CLI: delete-certificate-authority."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-pca-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-pca-code-examples-3.md
---

# AWS Private CA examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm-pca_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Private CA examples using AWS CLI: delete-certificate-authority.

## delete-certificate-authority

<a name="acm-pca_DeleteCertificateAuthority_cli_topic"></a>

The following code example shows how to use delete-certificate-authority.

AWS CLI
To delete a private certificate authority
The following delete-certificate-authority example deletes the certificate authority identified by the ARN.

```
aws acm-pca delete-certificate-authority \
    --certificate-authority-arn {{arn:aws:acm-pca:us-west-2:123456789012:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Delete your private CA](https://docs.aws.amazon.com/privateca/latest/userguide/PCADeleteCA.html) in the *AWS Private Certificate Authority User Guide*.
+  For API details, see [DeleteCertificateAuthority](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm-pca/delete-certificate-authority.html) in *AWS CLI Command Reference*.

## describe-certificate-authority-audit-report

<a name="acm-pca_DescribeCertificateAuthorityAuditReport_cli_topic"></a>

The following code example shows how to use describe-certificate-authority-audit-report.

AWS CLI
To describe an audit report for a certificate authority
The following describe-certificate-authority-audit-report example lists information about the specified audit report for the CA identified by the ARN.

```
aws acm-pca describe-certificate-authority-audit-report \
    --certificate-authority-arn {{arn:aws:acm-pca:us-west-2:123456789012:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --audit-report-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "AuditReportStatus": "SUCCESS",
    "S3BucketName": "amzn-s3-demo-bucket",
    "S3Key": "audit-report/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222.json",
    "CreatedAt": "2023-08-21T20:30:15.123000+00:00"
}
```
For more information, see [Use audit reports with your private CA](https://docs.aws.amazon.com/privateca/latest/userguide/PcaAuditReport.html) in the *AWS Private Certificate Authority User Guide*.
+  For API details, see [DescribeCertificateAuthorityAuditReport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm-pca/describe-certificate-authority-audit-report.html) in *AWS CLI Command Reference*.

## describe-certificate-authority

<a name="acm-pca_DescribeCertificateAuthority_cli_topic"></a>

The following code example shows how to use describe-certificate-authority.

AWS CLI
To describe a private certificate authority
The following describe-certificate-authority example lists information about the private CA identified by the ARN.

```
aws acm-pca describe-certificate-authority \
    --certificate-authority-arn {{arn:aws:acm-pca:us-west-2:123456789012:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:
