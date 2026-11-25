---
title: "ACM examples using AWS CLI: request-certificate"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ACM examples using AWS CLI: request-certificate."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples-8.md
---

# ACM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ACM examples using AWS CLI: request-certificate.

## request-certificate

<a name="acm_RequestCertificate_cli_topic"></a>

The following code example shows how to use request-certificate.

AWS CLI
To request a new ACM certificate
The following request-certificate example requests a new certificate for the www.example.com domain using DNS validation.

```
aws acm request-certificate \
    --domain-name {{www.example.com}} \
    --validation-method {{DNS}}
```
Output:

```
{
    "CertificateArn": "arn:aws:acm:us-west-2:123456789012:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
You can enter an idempotency token to distinguish between calls to request-certificate.

```
aws acm request-certificate \
    --domain-name {{www.example.com}} \
    --validation-method {{DNS}} \
    --idempotency-token {{91adc45q}}
```
You can enter one or more subject alternative names to request a certificate that will protect more than one apex domain.

```
aws acm request-certificate \
    --domain-name {{example.com}} \
    --validation-method {{DNS}} \
    --idempotency-token {{91adc45q}} \
    --subject-alternative-names {{www.example.net}}
```
You can enter an alternative name that can also be used to reach your website.

```
aws acm request-certificate \
    --domain-name {{example.com}} \
    --validation-method {{DNS}} \
    --idempotency-token {{91adc45q}} \
    --subject-alternative-names {{www.example.com}}
```
You can use an asterisk (\*) as a wildcard to create a certificate for several subdomains in the same domain.

```
aws acm request-certificate \
    --domain-name {{example.com}} \
    --validation-method {{DNS}} \
    --idempotency-token {{91adc45q}} \
    --subject-alternative-names {{*.example.com}}
```
You can also enter multiple alternative names.

## request-certificate (cont. 1)

```
aws acm request-certificate \
    --domain-name {{example.com}} \
    --validation-method {{DNS}} \
    --subject-alternative-names {{b.example.com}} {{c.example.com}} {{d.example.com}}
```
If you are using email for validation, you can enter domain validation options to specify the domain to which the validation email will be sent.

```
aws acm request-certificate \
    --domain-name {{example.com}} \
    --validation-method {{EMAIL}} \
    --subject-alternative-names {{www.example.com}} \
    --domain-validation-options {{DomainName=example.com,ValidationDomain=example.com}}
```
The following command opts out of certificate transparency logging when you request a new certificate.

```
aws acm request-certificate \
    --domain-name {{www.example.com}} \
    --validation-method {{DNS}} \
    --options {{CertificateTransparencyLoggingPreference=DISABLED}} \
    --idempotency-token {{184627}}
```
For more information, see [AWS Certificate Manager public certificates](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-request-public.html) in the *AWS Certificate Manager User Guide*.
+  For API details, see [RequestCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm/request-certificate.html) in *AWS CLI Command Reference*.

## resend-validation-email

<a name="acm_ResendValidationEmail_cli_topic"></a>

The following code example shows how to use resend-validation-email.

AWS CLI
To resend validation email for your ACM certificate request
The following resend-validation-email example tells the Amazon certificate authority to send validation email to the appropriate addresses.

```
aws acm resend-validation-email \
    --certificate-arn {{arn:aws:acm:region:account:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --domain {{www.example.com}} \
    --validation-domain {{example.com}}
```
This command produces no output.
For more information, see [AWS Certificate Manager email validation](https://docs.aws.amazon.com/acm/latest/userguide/email-validation.html) in the *AWS Certificate Manager User Guide*.
+  For API details, see [ResendValidationEmail](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm/resend-validation-email.html) in *AWS CLI Command Reference*.
