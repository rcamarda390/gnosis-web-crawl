---
title: "Route 53 Resolver examples using AWS CLI: list-firewall-rule-group-associations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53resolver_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Route 53 Resolver examples using AWS CLI: list-firewall-rule-group-associations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53resolver-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53resolver-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-route53resolver-code-examples-15.md
---

# Route 53 Resolver examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_route53resolver_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route 53 Resolver examples using AWS CLI: list-firewall-rule-group-associations.

## list-firewall-rule-group-associations

<a name="route53resolver_ListFirewallRuleGroupAssociations_cli_topic"></a>

The following code example shows how to use list-firewall-rule-group-associations.

AWS CLI
To list DNS Firewall rule group associations
The following list-firewall-rule-group-associations example lists your DNS Firewall rule group associations with Amazon VPCs.

```
aws route53resolver list-firewall-rule-group-associations
```
Output:

```
{
    "FirewallRuleGroupAssociations": [
        {
            "Id": "rslvr-frgassoc-57e8873d7example",
            "Arn": "arn:aws:route53resolver:us-west-2:123456789012:firewall-rule-group-association/rslvr-frgassoc-57e8873d7example",
            "FirewallRuleGroupId": "rslvr-frg-47f93271fexample",
            "VpcId": "vpc-31e92222",
            "Name": "test-association",
            "Priority": 101,
            "MutationProtection": "DISABLED",
            "Status": "UPDATING",
            "StatusMessage": "Creating Firewall Rule Group Association",
            "CreatorRequestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "CreationTime": "2021-05-25T21:47:48.755768Z",
            "ModificationTime": "2021-05-25T21:47:48.755768Z"
        }
    ]
}
```
For more information, see [Managing associations between your VPC and Route 53 Resolver DNS Firewall rule group](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-vpc-associating-rule-group.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListFirewallRuleGroupAssociations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53resolver/list-firewall-rule-group-associations.html) in *AWS CLI Command Reference*.

## list-firewall-rule-groups

<a name="route53resolver_ListFirewallRuleGroups_cli_topic"></a>

The following code example shows how to use list-firewall-rule-groups.

AWS CLI
To get a list of your Firewall rule groups
The following list-firewall-rule-groups example lists your DNS Firewall rule groups.

```
aws route53resolver list-firewall-rule-groups
```
Output:

```
{
    "FirewallRuleGroups": [
        {
            "Id": "rslvr-frg-47f93271fexample",
            "Arn": "arn:aws:route53resolver:us-west-2:123456789012:firewall-rule-group/rslvr-frg-47f93271fexample",
            "Name": "test",
            "OwnerId": "123456789012",
            "CreatorRequestId": "my-request-id",
            "ShareStatus": "NOT_SHARED"
        }
    ]
}
```
For more information, see [Managing rule groups and rules in DNS Firewall](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-rule-group-managing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListFirewallRuleGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53resolver/list-firewall-rule-groups.html) in *AWS CLI Command Reference*.

## list-firewall-rules

<a name="route53resolver_ListFirewallRules_cli_topic"></a>

The following code example shows how to use list-firewall-rules.

AWS CLI
To list firewall rules
The following list-firewall-rules example list all of your DNS Firewall rules within a firewall rule group.

```
aws route53resolver list-firewall-rules \
    --firewall-rule-group-id {{rslvr-frg-47f93271fexample}}
```
Output:

```
{
    "FirewallRules": [
        {
            "FirewallRuleGroupId": "rslvr-frg-47f93271fexample",
            "FirewallDomainListId": "rslvr-fdl-9e956e9ffexample",
            "Name": "allow-rule",
            "Priority": 101,
            "Action": "ALLOW",
            "CreatorRequestId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "CreationTime": "2021-05-25T21:44:00.346093Z",
            "ModificationTime": "2021-05-25T21:44:00.346093Z"
        }
    ]
}
```
For more information, see [Managing rule groups and rules in DNS Firewall](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-rule-group-managing.html) in the *Amazon Route 53 Developer Guide*.
+  For API details, see [ListFirewallRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/route53resolver/list-firewall-rules.html) in *AWS CLI Command Reference*.
