---
title: "Route 53 domain registration examples using AWS CLI: transfer-domain (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53-domains_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 domain registration examples using AWS CLI: transfer-domain (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-domains-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-domains-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-domains-code-examples-11.md
---

# Route 53 domain registration examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53-domains_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 domain registration examples using AWS CLI: transfer-domain (cont. 2).

## transfer-domain (cont. 2)

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
To confirm that the operation succeeded, you can run get-operation-detail. For more information, see [get-operation-detail](https://docs.aws.amazon.com/cli/latest/reference/route53domains/get-operation-detail.html) .
For more information, see [Transferring Registration for a Domain to Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-transfer-to-route-53.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [TransferDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53domains/transfer-domain.html) in *AWS CLI Command Reference*.

## update-domain-contact-privacy

<a name="route-53-domains_UpdateDomainContactPrivacy_cli_topic"></a>

The following code example shows how to use update-domain-contact-privacy.

AWS CLI
To update the privacy settings for the contacts for a domain
The following update-domain-contact-privacy example turns off privacy protection for the administrative contact for the example.com domain. This command runs only in the us-east-1 Region.
If your default region is set to us-east-1, you can omit the region parameter.

```
aws route53domains update-domain-contact-privacy \
    --region {{us-east-1}} \
    --domain-name {{example.com}} \
    --no-admin-privacy
```
Output:

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
To confirm that the operation succeeded, you can run get-operation-detail. For more information, see [get-operation-detail](https://docs.aws.amazon.com/cli/latest/reference/route53domains/get-operation-detail.html) .
For more information, see [Enabling or Disabling Privacy Protection for Contact Information for a Domain](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-privacy-protection.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [UpdateDomainContactPrivacy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53domains/update-domain-contact-privacy.html) in *AWS CLI Command Reference*.

## update-domain-contact

<a name="route-53-domains_UpdateDomainContact_cli_topic"></a>

The following code example shows how to use update-domain-contact.

AWS CLI
To update the contact information for a domain
The following update-domain-contact example updates the contact information for a domain, getting the parameters from the JSON-formatted file C:\temp\update-domain-contact.json.
This command runs only in the us-east-1 Region. If your default region is set to us-east-1, you can omit the region parameter.

```
aws route53domains update-domain-contact \
    --region {{us-east-1}} \
    --cli-input-json file://C:\temp\update-domain-contact.json
```
Contents of C:\temp\update-domain-contact.json:
