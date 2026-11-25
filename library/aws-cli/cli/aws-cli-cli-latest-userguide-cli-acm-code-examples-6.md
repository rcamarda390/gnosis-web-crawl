---
title: "ACM examples using AWS CLI: list-certificates (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ACM examples using AWS CLI: list-certificates (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-acm-code-examples-7.md
---

# ACM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_acm_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ACM examples using AWS CLI: list-certificates (cont. 1).

## list-certificates (cont. 1)

```
aws acm list-certificates \
    --certificate-statuses {{PENDING_VALIDATION}}
```
You can also filter your output by using the includes argument. The following command displays certificates filtered on the following properties. The certificates to be displayed:
Specify that the RSA algorithm and a 2048 bit key are used to generate key pairs.Contain a Key Usage extension that specifies that the certificates can be used to create digital signatures.Contain an Extended Key Usage extension that specifies that the certificates can be used for code signing.
To display the certificates that have these properties, use the following command.

```
aws acm list-certificates \
    --max-items {{10}} \
    --includes {{extendedKeyUsage=CODE_SIGNING,keyUsage=DIGITAL_SIGNATURE,keyTypes=RSA_2048}}
```
For more information, see [Search certificates managed by AWS Certificate Manager](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-list.html) in the *AWS Certificate Manager User Guide*.
+  For API details, see [ListCertificates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm/list-certificates.html) in *AWS CLI Command Reference*.

## list-tags-for-certificate

<a name="acm_ListTagsForCertificate_cli_topic"></a>

The following code example shows how to use list-tags-for-certificate.

AWS CLI
To list the tags applied to an ACM Certificate
The following list-tags-for-certificate example lists the tags applied to a certificate in your account.

```
aws acm list-tags-for-certificate \
    --certificate-arn {{arn:aws:acm:region:account:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "Tags": [
        {
            "Value": "Website",
            "Key": "Purpose"
        },
        {
            "Value": "Alice",
            "Key": "Admin"
        }
    ]
}
```
For more information, see [Tag AWS Certificate Manager resources](https://docs.aws.amazon.com/acm/latest/userguide/tags.html) in the *AWS Certificate Manager User Guide*.
+  For API details, see [ListTagsForCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm/list-tags-for-certificate.html) in *AWS CLI Command Reference*.

## remove-tags-from-certificate

<a name="acm_RemoveTagsFromCertificate_cli_topic"></a>

The following code example shows how to use remove-tags-from-certificate.

AWS CLI
To remove a tag from an ACM Certificate
The following remove-tags-from-certificate example removes two tags from the specified certificate. Use a space to separate multiple tags.

```
aws acm remove-tags-from-certificate \
    --certificate-arn {{arn:aws:acm:region:account:certificate/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tags {{Key=Admin,Value=Alice}} {{Key=Purpose,Value=Website}}
```
This command produces no output.
For more information, see [Tag AWS Certificate Manager resources](https://docs.aws.amazon.com/acm/latest/userguide/tags.html) in the *AWS Certificate Manager User Guide*.
+  For API details, see [RemoveTagsFromCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/acm/remove-tags-from-certificate.html) in *AWS CLI Command Reference*.
