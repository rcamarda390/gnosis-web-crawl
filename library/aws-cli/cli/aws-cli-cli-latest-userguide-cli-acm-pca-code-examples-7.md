---
title: "AWS Private CA examples using AWS CLI: tag-certificate-authority"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm-pca_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Private CA examples using AWS CLI: tag-certificate-authority."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-pca-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-pca-code-examples-6.md
---

# AWS Private CA examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm-pca_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Private CA examples using AWS CLI: tag-certificate-authority.

## tag-certificate-authority

<a name="acm-pca_TagCertificateAuthority_cli_topic"></a>

The following code example shows how to use tag-certificate-authority.

AWS CLI
To attach tags to a private certificate authority
The following tag-certificate-authority example attaches one or more tags to your private CA.

```
aws acm-pca tag-certificate-authority \
    --certificate-authority-arn {{arn:aws:acm-pca:us-west-2:123456789012:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tags {{Key=Admin,Value=Alice}}
```
This command produces no output.
For more information, see [Add tags for your private CA](https://docs.aws.amazon.com/privateca/latest/userguide/PcaCaTagging.html) in the *AWS Private Certificate Authority User Guide*.
+  For API details, see [TagCertificateAuthority](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm-pca/tag-certificate-authority.html) in *AWS CLI Command Reference*.

## untag-certificate-authority

<a name="acm-pca_UntagCertificateAuthority_cli_topic"></a>

The following code example shows how to use untag-certificate-authority.

AWS CLI
To remove one or more tags from your private certificate authority
The following untag-certificate-authority example removes tags from the private CA identified by the ARN.

```
aws acm-pca untag-certificate-authority \
    --certificate-authority-arn {{arn:aws:acm-pca:us-west-2:123456789012:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tags {{Key=Purpose,Value=Website}}
```
This command produces no output.
For more information, see [Add tags for your private CA](https://docs.aws.amazon.com/privateca/latest/userguide/PcaCaTagging.html) in the *AWS Private Certificate Authority User Guide*.
+  For API details, see [UntagCertificateAuthority](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm-pca/untag-certificate-authority.html) in *AWS CLI Command Reference*.

## update-certificate-authority

<a name="acm-pca_UpdateCertificateAuthority_cli_topic"></a>

The following code example shows how to use update-certificate-authority.

AWS CLI
To update the configuration of your private certificate authority
The following update-certificate-authority example updates the status and configuration of the private CA identified by the ARN.

```
aws acm-pca update-certificate-authority \
    --certificate-authority-arn {{arn:aws:acm-pca:us-west-2:123456789012:certificate-authority/12345678-1234-1234-1234-1232456789012}} \
    --revocation-configuration file://C:\revoke_config.txt \
    --status {{"DISABLED"}}
```
Contents of C:\revoke_config.txt:

```
{
    "CrlConfiguration": {
        "Enabled": true,
        "ExpirationInDays": 7,
        "CustomCname": "crl.example.com",
        "S3BucketName": "amzn-s3-demo-bucket"
    }
}
```
This command produces no output.
For more information, see [Update a private CA in AWS Private Certificate Authority](https://docs.aws.amazon.com/privateca/latest/userguide/PCAUpdateCA.html) in the *AWS Private Certificate Authority User Guide*.
+  For API details, see [UpdateCertificateAuthority](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm-pca/update-certificate-authority.html) in *AWS CLI Command Reference*.
