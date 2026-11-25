---
title: "AWS WAFV2 examples using AWS CLI: check-capacity (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_wafv2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS WAFV2 examples using AWS CLI: check-capacity (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-wafv2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-wafv2-code-examples-3.md
---

# AWS WAFV2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_wafv2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS WAFV2 examples using AWS CLI: check-capacity (cont. 2).

## check-capacity (cont. 2)

```
{
    "Capacity":15
}
```
For more information, see [AWS WAF Web ACL Capacity Units (WCU)](https://docs.aws.amazon.com/waf/latest/developerguide/aws-waf-capacity-units.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [CheckCapacity](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/wafv2/check-capacity.html) in *AWS CLI Command Reference*.

## create-ip-set

<a name="wafv2_CreateIpSet_cli_topic"></a>

The following code example shows how to use create-ip-set.

AWS CLI
To create an IP set for use in your web ACLs and rule groups
The following create-ip-set example creates an IP set with a single address range specification.

```
aws wafv2 create-ip-set \
    --name {{testip}} \
    --scope {{REGIONAL}} \
    --ip-address-version {{IPV4}} \
    --addresses {{198.51.100.0/16}}
```
Output:

```
{
    "Summary":{
        "ARN":"arn:aws:wafv2:us-west-2:123456789012:regional/ipset/testip/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "Description":"",
        "Name":"testip",
        "LockToken":"a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Id":"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    }
}
```
For more information, see [IP Sets and Regex Pattern Sets](https://docs.aws.amazon.com/waf/latest/developerguide/waf-referenced-set-managing.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [CreateIpSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/wafv2/create-ip-set.html) in *AWS CLI Command Reference*.

## create-regex-pattern-set

<a name="wafv2_CreateRegexPatternSet_cli_topic"></a>

The following code example shows how to use create-regex-pattern-set.

AWS CLI
To create a regex pattern set for use in your web ACLs and rule groups
The following create-regex-pattern-set example creates a regex pattern set with two regex patterns specified.

```
aws wafv2 create-regex-pattern-set \
    --name {{regexPatterSet01}} \
    --scope {{REGIONAL}} \
    --description '{{Test web-acl}}' \
    --regular-expression-list '{{[{"RegexString": "/[0-9]*/"},{"RegexString": "/[a-z]*/"}]}}'
```
Output:

```
{
    "Summary":{
        "ARN":"arn:aws:wafv2:us-west-2:123456789012:regional/regexpatternset/regexPatterSet01/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "Description":"Test web-acl",
        "Name":"regexPatterSet01",
        "LockToken":"a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Id":"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    }
}
```
For more information, see [IP Sets and Regex Pattern Sets](https://docs.aws.amazon.com/waf/latest/developerguide/waf-referenced-set-managing.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [CreateRegexPatternSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/wafv2/create-regex-pattern-set.html) in *AWS CLI Command Reference*.

## create-rule-group

<a name="wafv2_CreateRuleGroup_cli_topic"></a>

The following code example shows how to use create-rule-group.

AWS CLI
To create a custom rule group for use in your web ACLs
The following create-rule-group example creates a custom rule group for regional use. The rule statements for the group are provided in a JSON-formatted file. The --cli-binary-format raw-in-base64-out option lets you specify the SearchString value as plain text instead of base64.

```
aws wafv2 create-rule-group \
    --name {{"TestRuleGroup"}} \
    --scope {{REGIONAL}} \
    --capacity {{250}} \
    --rules {{file://waf-rule.json}} \
    --visibility-config {{SampledRequestsEnabled=true,CloudWatchMetricsEnabled=true,MetricName=TestRuleGroupMetrics}} \
    --cli-binary-format {{raw-in-base64-out}}
```
Contents of waf-rule.json:
