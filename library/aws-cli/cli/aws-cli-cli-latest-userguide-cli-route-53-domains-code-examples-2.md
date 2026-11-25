---
title: "Route 53 domain registration examples using AWS CLI: delete-tags-for-domain"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53-domains_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 domain registration examples using AWS CLI: delete-tags-for-domain."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-domains-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route-53-domains-code-examples-3.md
---

# Route 53 domain registration examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route-53-domains_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 domain registration examples using AWS CLI: delete-tags-for-domain.

## delete-tags-for-domain

<a name="route-53-domains_DeleteTagsForDomain_cli_topic"></a>

The following code example shows how to use delete-tags-for-domain.

AWS CLI
To delete tags for a domain
The following delete-tags-for-domain example deletes three tags from the specified domain. Note that you specify only the tag key, not the tag value.
This command runs only in the us-east-1 Region. If your default region is set to us-east-1, you can omit the region parameter.

```
aws route53domains delete-tags-for-domain \
    --region {{us-east-1}} \
    --domain-name {{example.com}} \
    --tags-to-delete {{accounting-key}} {{hr-key}} {{engineering-key}}
```
This command produces no output.
To confirm that the tags were deleted, you can run [list-tags-for-domain](https://docs.aws.amazon.com/cli/latest/reference/route53domains/list-tags-for-domain.html) . For more information, see [Tagging Amazon Route 53 Resources](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/tagging-resources.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [DeleteTagsForDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53domains/delete-tags-for-domain.html) in *AWS CLI Command Reference*.

## disable-domain-auto-renew

<a name="route-53-domains_DisableDomainAutoRenew_cli_topic"></a>

The following code example shows how to use disable-domain-auto-renew.

AWS CLI
To disable automatic renewal of a domain
The following disable-domain-auto-renew example configures Route 53 to *not* automatically renew the domain example.com before registration for the domain expires.
This command runs only in the us-east-1 Region. If your default region is set to us-east-1, you can omit the region parameter.

```
aws route53domains disable-domain-auto-renew \
    --region {{us-east-1}} \
    --domain-name {{example.com}}
```
This command produces no output.
To confirm that the setting was changed, you can run [get-domain-detail](https://docs.aws.amazon.com/cli/latest/reference/route53domains/get-domain-detail.html) . If automatic renewal is disabled, the value of AutoRenew is False.
For more information, see [Renewing registration for a domain](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-renew.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [DisableDomainAutoRenew](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53domains/disable-domain-auto-renew.html) in *AWS CLI Command Reference*.

## disable-domain-transfer-lock

<a name="route-53-domains_DisableDomainTransferLock_cli_topic"></a>

The following code example shows how to use disable-domain-transfer-lock.

AWS CLI
To disable the transfer lock on a domain
The following disable-domain-transfer-lock example removes the transfer lock on the domain example.com so that the domain can be transferred to another registrar. This command changes the clientTransferProhibited status.
This command runs only in the us-east-1 Region. If your default region is set to us-east-1, you can omit the region parameter.

```
aws route53domains disable-domain-transfer-lock \
    --region {{us-east-1}} \
    --domain-name {{example.com}}
```
Output:

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
To confirm that the transfer lock has been changed, you can run [get-domain-detail](https://docs.aws.amazon.com/cli/latest/reference/route53domains/get-domain-detail.html) . When the transfer lock is disabled, the value of StatusList does *not* include clientTransferProhibited.
For more information about the transfer process, see [Transferring a Domain from Amazon Route 53 to Another Registrar](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-transfer-from-route-53.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [DisableDomainTransferLock](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53domains/disable-domain-transfer-lock.html) in *AWS CLI Command Reference*.
