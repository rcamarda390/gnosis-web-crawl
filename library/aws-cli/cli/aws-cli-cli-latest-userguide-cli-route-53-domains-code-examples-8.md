---
title: "Route 53 domain registration examples using AWS CLI: renew-domain"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53-domains_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 domain registration examples using AWS CLI: renew-domain."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-domains-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-domains-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-domains-code-examples-9.md
---

# Route 53 domain registration examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53-domains_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 domain registration examples using AWS CLI: renew-domain.

## renew-domain

<a name="route-53-domains_RenewDomain_cli_topic"></a>

The following code example shows how to use renew-domain.

AWS CLI
To renew a domain
The following renew-domain example renews the specified domain for five years. To get the value for current-expiry-year, use the get-domain-detail command, and convert the value of ExpirationDate from Unix format.
This command runs only in the us-east-1 Region. If your default region is set to us-east-1, you can omit the region parameter.

```
aws route53domains renew-domain \
    --region {{us-east-1}} \
    --domain-name {{example.com}} \
    --duration-in-years {{5}} \
    --current-expiry-year {{2020}}
```
Output:

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
To confirm that the operation succeeded, you can run get-operation-detail. For more information, see [get-operation-detail](https://docs.aws.amazon.com/cli/latest/reference/route53domains/get-operation-detail.html).
The registry for each top-level domain (TLD), such as .com or .org, controls the maximum number of years that you can renew a domain for. To get the maximum renewal period for your domain, see the "Registration and Renewal Period" section for your TLD in [Domains That You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html) in the *Amazon Route 53 Developer Guide*.
For more information, see [Renewing Registration for a Domain](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-renew.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [RenewDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53domains/renew-domain.html) in *AWS CLI Command Reference*.

## resend-contact-reachability-email

<a name="route-53-domains_ResendContactReachabilityEmail_cli_topic"></a>

The following code example shows how to use resend-contact-reachability-email.

AWS CLI
To resend the confirmation email to the current email address for the registrant contact
The following resend-contact-reachability-email example resends the confirmation email to the current email address for the registrant contact for the example.com domain.
This command runs only in the us-east-1 Region. If your default region is set to us-east-1, you can omit the region parameter.

```
aws route53domains resend-contact-reachability-email \
    --region {{us-east-1}} \
    --domain-name {{example.com}}
```
Output:

```
{
    "domainName": "example.com",
    "emailAddress": "moliveira@example.com",
    "isAlreadyVerified": true
}
```
If the value of isAlreadyVerified is true, as in this example, the registrant contact has already confirmed that the specified email address is reachable.
For more information, see [Resending Authorization and Confirmation Emails](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-click-email-link.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ResendContactReachabilityEmail](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53domains/resend-contact-reachability-email.html) in *AWS CLI Command Reference*.
