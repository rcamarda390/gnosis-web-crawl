---
title: "ACM examples using AWS CLI: get-certificate (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ACM examples using AWS CLI: get-certificate (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples-6.md
---

# ACM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ACM examples using AWS CLI: get-certificate (cont. 2).

## get-certificate (cont. 2)

For more information, see [View AWS Certificate Manager certificate details](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-describe.html) in the *AWS Certificate Manager User Guide*.
+  For API details, see [GetCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm/get-certificate.html) in *AWS CLI Command Reference*.

## import-certificate

<a name="acm_ImportCertificate_cli_topic"></a>

The following code example shows how to use import-certificate.

AWS CLI
To import a certificate into ACM.
The following import-certificate example imports a certificate into ACM. Replace the file names with your own.

```
aws acm import-certificate \
    --certificate {{fileb://Certificate.pem}} \
    --certificate-chain {{fileb://CertificateChain.pem}} \
    --private-key {{fileb://PrivateKey.pem}}
```
Contents of Certificate.pem:

```
-----BEGIN CERTIFICATE-----
EXAMPLECERTIFICATEDATA...
-----END CERTIFICATE-----
```
Contents of CertificateChain.pem:

```
-----BEGIN CERTIFICATE-----
EXAMPLEINTERMEDIATECERTIFICATEDATA...
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
EXAMPLEROOTCERTIFICATEDATA...
-----END CERTIFICATE-----
```
Contents of PrivateKey.pem:

```
-----BEGIN PRIVATE KEY-----
EXAMPLEPRIVATEKEYDATA...
-----END PRIVATE KEY-----
```
Output:

```
{
    "CertificateArn": "arn:aws:acm:us-west-2:123456789012:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Import certificates into AWS Certificate Manager](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html) in the *AWS Certificate Manager User Guide*.
+  For API details, see [ImportCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm/import-certificate.html) in *AWS CLI Command Reference*.

## list-certificates

<a name="acm_ListCertificates_cli_topic"></a>

The following code example shows how to use list-certificates.

AWS CLI
To list the ACM certificates for an AWS account
The following list-certificates example lists the ARNs of the certificates in your account.

```
aws acm list-certificates
```
Output:

```
{
    "CertificateSummaryList": [
        {
            "CertificateArn": "arn:aws:acm:region:account:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "DomainName": "www.example.com"
        },
        {
            "CertificateArn": "arn:aws:acm:region:account:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "DomainName": "www.example.net"
        }
    ]
}
```
You can decide how many certificates you want to display each time you call list-certificates. For example, if you have four certificates and you want to display no more than two at a time, set the max-items argument to 2 as in the following example.

```
aws acm list-certificates \
    --max-items {{2}}
```
Two certificate ARNs and a NextToken value are displayed.
Output:

```
{
    "CertificateSummaryList": [
        {
            "CertificateArn": "arn:aws:acm:region:account:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "DomainName": "www.example.com"
        },
        {
            "CertificateArn": "arn:aws:acm:region:account:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "DomainName": "www.example.net"
        }
    ],
    "NextToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
}
```
To display the next two certificates in your account, set this NextToken value in your next call.

```
aws acm list-certificates \
    --max-items {{2}} \
    --next-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
You can filter your output by using the certificate-statuses argument. The following command displays certificates that have a PENDING\_VALIDATION status.
