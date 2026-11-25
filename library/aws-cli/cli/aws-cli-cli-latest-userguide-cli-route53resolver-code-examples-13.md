---
title: "Route 53 Resolver examples using AWS CLI: list-firewall-configs"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53resolver_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 Resolver examples using AWS CLI: list-firewall-configs."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53resolver-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53resolver-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53resolver-code-examples-14.md
---

# Route 53 Resolver examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53resolver_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 Resolver examples using AWS CLI: list-firewall-configs.

## list-firewall-configs

<a name="route53resolver_ListFirewallConfigs_cli_topic"></a>

The following code example shows how to use list-firewall-configs.

AWS CLI
To list firewall configs
The following list-firewall-configs example lists your DNS Firewall configurations.

```
aws route53resolver list-firewall-configs
```
Output:

```
{
    "FirewallConfigs": [
        {
            "Id": "rslvr-fc-86016850cexample",
            "ResourceId": "vpc-31e92222",
            "OwnerId": "123456789012",
            "FirewallFailOpen": "DISABLED"
        }
    ]
}
```
For more information, see [DNS Firewall VPC configuration](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-vpc-configuration.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListFirewallConfigs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53resolver/list-firewall-configs.html) in *AWS CLI Command Reference*.

## list-firewall-domain-lists

<a name="route53resolver_ListFirewallDomainLists_cli_topic"></a>

The following code example shows how to use list-firewall-domain-lists.

AWS CLI
To list all of Route 53 Resolver DNS Firewall domain lists
The following list-firewall-domain-lists example lists all the domain lists.

```
aws route53resolver list-firewall-domain-lists
```
Output:

```
{
    "FirewallDomainLists": [
        {
            "Id": "rslvr-fdl-2c46f2ecfexample",
            "Arn": "arn:aws:route53resolver:us-west-2:123456789012:firewall-domain-list/rslvr-fdl-2c46f2ecfexample",
            "Name": "AWSManagedDomainsMalwareDomainList",
            "CreatorRequestId": "AWSManagedDomainsMalwareDomainList",
            "ManagedOwnerName": "Route 53 Resolver DNS Firewall"
        },
        {
            "Id": "rslvr-fdl-aa970e9e1example",
            "Arn": "arn:aws:route53resolver:us-west-2:123456789012:firewall-domain-list/rslvr-fdl-aa970e9e1example",
            "Name": "AWSManagedDomainsBotnetCommandandControl",
            "CreatorRequestId": "AWSManagedDomainsBotnetCommandandControl",
            "ManagedOwnerName": "Route 53 Resolver DNS Firewall"
        },
        {
            "Id": "rslvr-fdl-42b60677cexample",
            "Arn": "arn:aws:route53resolver:us-west-2:123456789111:firewall-domain-list/rslvr-fdl-42b60677cexample",
            "Name": "test",
            "CreatorRequestId": "my-request-id"
        }
    ]
}
```
For more information, see [Route 53 Resolver DNS Firewall domain lists](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-domain-lists.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListFirewallDomainLists](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53resolver/list-firewall-domain-lists.html) in *AWS CLI Command Reference*.

## list-firewall-domains

<a name="route53resolver_ListFirewallDomains_cli_topic"></a>

The following code example shows how to use list-firewall-domains.

AWS CLI
To list domains in a domain list
The following list-firewall-domains example lists the domains in a DNS Firewall domain list that you specify.

```
aws route53resolver list-firewall-domains \
    --firewall-domain-list-id {{rslvr-fdl-d61cbb2cbexample}}
```
Output:

```
{
    "Domains": [
        "test1.com.",
        "test2.com.",
        "test3.com."
    ]
}
```
For more information, see [Managing your own domain lists](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-user-managed-domain-lists.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListFirewallDomains](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53resolver/list-firewall-domains.html) in *AWS CLI Command Reference*.
