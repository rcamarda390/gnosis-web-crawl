---
title: "AWS WAFV2 examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_wafv2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS WAFV2 examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-wafv2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-wafv2-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-wafv2-code-examples-18.md
---

# AWS WAFV2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_wafv2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS WAFV2 examples using AWS CLI: untag-resource.

## untag-resource

<a name="wafv2_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from an AWS WAF resource
The following untag-resource example removes the tag with the key KeyName from the specified web ACL.

```
aws wafv2 untag-resource \
    --resource-arn {{arn:aws:wafv2:us-west-2:123456789012:regional/webacl/apiGatewayWebAcl/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --tag-keys {{"KeyName"}}
```
This command produces no output.
For more information, see [Getting Started with AWS WAF](https://docs.aws.amazon.com/waf/latest/developerguide/getting-started.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/wafv2/untag-resource.html) in *AWS CLI Command Reference*.

## update-ip-set

<a name="wafv2_UpdateIpSet_cli_topic"></a>

The following code example shows how to use update-ip-set.

AWS CLI
To modify the settings for an existing IP set
The following update-ip-set example updates the settings for the specified IP set. This call requires an ID, which you can obtain from the call, list-ip-sets, and a lock token which you can obtain from the calls, list-ip-sets and get-ip-set. This call also returns a lock token that you can use for a subsequent update.

```
aws wafv2 update-ip-set \
    --name {{testip}} \
    --scope {{REGIONAL}} \
    --id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --addresses {{198.51.100.0/16}} \
    --lock-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "NextLockToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
}
```
For more information, see [IP Sets and Regex Pattern Sets](https://docs.aws.amazon.com/waf/latest/developerguide/waf-referenced-set-managing.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateIpSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/wafv2/update-ip-set.html) in *AWS CLI Command Reference*.

## update-regex-pattern-set

<a name="wafv2_UpdateRegexPatternSet_cli_topic"></a>

The following code example shows how to use update-regex-pattern-set.

AWS CLI
To modify the settings for an existing regex pattern set
The following update-regex-pattern-set example updates the settings for the specified regex pattern set. This call requires an ID, which you can obtain from the call, list-regex-pattern-sets, and a lock token which you can obtain from the calls, list-regex-pattern-sets and get-regex-pattern-set. This call also returns a lock token that you can use for a subsequent update.

```
aws wafv2 update-regex-pattern-set \
    --name {{ExampleRegex}} \
    --scope {{REGIONAL}} \
    --id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --regular-expression-list RegexString="^.+$"  \
    --lock-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "NextLockToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
}
```
For more information, see [IP Sets and Regex Pattern Sets](https://docs.aws.amazon.com/waf/latest/developerguide/waf-referenced-set-managing.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateRegexPatternSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/wafv2/update-regex-pattern-set.html) in *AWS CLI Command Reference*.
