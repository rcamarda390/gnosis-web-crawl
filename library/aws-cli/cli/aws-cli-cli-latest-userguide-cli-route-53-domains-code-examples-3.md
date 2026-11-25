---
title: "Route 53 domain registration examples using AWS CLI: enable-domain-auto-renew"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53-domains_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 domain registration examples using AWS CLI: enable-domain-auto-renew."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-domains-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-domains-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-domains-code-examples-4.md
---

# Route 53 domain registration examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53-domains_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 domain registration examples using AWS CLI: enable-domain-auto-renew.

## enable-domain-auto-renew

<a name="route-53-domains_EnableDomainAutoRenew_cli_topic"></a>

The following code example shows how to use enable-domain-auto-renew.

AWS CLI
To enable automatic renewal of a domain
The following enable-domain-auto-renew example configures Route 53 to automatically renew the domain example.com before registration for the domain expires.
This command runs only in the us-east-1 Region. If your default region is set to us-east-1, you can omit the region parameter.

```
aws route53domains enable-domain-auto-renew \
    --region {{us-east-1}} \
    --domain-name {{example.com}}
```
This command produces no output. To confirm that the setting was changed, you can run [get-domain-detail](https://docs.aws.amazon.com/cli/latest/reference/route53domains/get-domain-detail.html) . If automatic renewal is enabled, the value of AutoRenew is True.
For more information, see [Renewing registration for a domain](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-renew.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [EnableDomainAutoRenew](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53domains/enable-domain-auto-renew.html) in *AWS CLI Command Reference*.

## enable-domain-transfer-lock

<a name="route-53-domains_EnableDomainTransferLock_cli_topic"></a>

The following code example shows how to use enable-domain-transfer-lock.

AWS CLI
To enable the transfer lock on a domain
The following enable-domain-transfer-lock example locks the specified domain so that it can't be transferred to another registrar. This command changes the clientTransferProhibited status.
This command runs only in the us-east-1 Region. If your default region is set to us-east-1, you can omit the region parameter.

```
aws route53domains enable-domain-transfer-lock \
    --region {{us-east-1}} \
    --domain-name {{example.com}}
```
Output:

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
To confirm that the transfer lock has been changed, you can run [get-domain-detail](https://docs.aws.amazon.com/cli/latest/reference/route53domains/get-domain-detail.html) . When the transfer lock is enabled, the value of StatusList includes clientTransferProhibited.
For more information about the transfer process, see [Transferring a Domain from Amazon Route 53 to Another Registrar](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-transfer-from-route-53.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [EnableDomainTransferLock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53domains/enable-domain-transfer-lock.html) in *AWS CLI Command Reference*.

## get-contact-reachability-status

<a name="route-53-domains_GetContactReachabilityStatus_cli_topic"></a>

The following code example shows how to use get-contact-reachability-status.

AWS CLI
To determine whether the registrant contact has responded to a confirmation email
The following get-contact-reachability-status example returns information about whether the registrant contact for the specified domain has responded to a confirmation email.
This command runs only in the us-east-1 Region. If your default region is set to us-east-1, you can omit the region parameter.

```
aws route53domains get-contact-reachability-status \
    --region {{us-east-1}} \
    --domain-name {{example.com}}
```
Output:

```
{
    "domainName": "example.com",
    "status": "DONE"
}
```
For more information, see [Resending Authorization and Confirmation Emails](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-click-email-link.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [GetContactReachabilityStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53domains/get-contact-reachability-status.html) in *AWS CLI Command Reference*.
