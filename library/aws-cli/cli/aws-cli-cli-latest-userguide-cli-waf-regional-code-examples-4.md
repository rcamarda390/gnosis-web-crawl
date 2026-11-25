---
title: "AWS WAF Classic Regional examples using AWS CLI: update-web-acl"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_waf-regional_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS WAF Classic Regional examples using AWS CLI: update-web-acl."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-waf-regional-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-waf-regional-code-examples-3.md
---

# AWS WAF Classic Regional examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_waf-regional_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS WAF Classic Regional examples using AWS CLI: update-web-acl.

## update-web-acl

<a name="waf-regional_UpdateWebAcl_cli_topic"></a>

The following code example shows how to use update-web-acl.

AWS CLI
To update a web ACL
The following update-web-acl example deletes an ActivatedRule object in a WebACL. Because the updates value contains embedded double quotes, you must surround the entire value in single quotes.

```
aws waf-regional update-web-acl \
    --web-acl-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --change-token {{12cs345-67cd-890b-1cd2-c3a4567d89f1}} \
    --updates Action="DELETE",ActivatedRule='{Priority=1,RuleId="WAFRule-1-Example",Action={Type="ALLOW"},Type="ALLOW"}'
```
Output:

```
{
    "ChangeToken": "12cs345-67cd-890b-1cd2-c3a4567d89f1"
}
```
For more information, see [Working with Web ACLs](https://docs.aws.amazon.com/waf/latest/developerguide/web-acl-working-with.html) in the *AWS WAF Developer Guide*.
+  For API details, see [UpdateWebAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/waf-regional/update-web-acl.html) in *AWS CLI Command Reference*.

## update-xss-match-set

<a name="waf-regional_UpdateXssMatchSet_cli_topic"></a>

The following code example shows how to use update-xss-match-set.

AWS CLI
To update an XSSMatchSet
The following update-xss-match-set example deletes an XssMatchTuple object (filters) in an XssMatchSet. Because the updates value contains embedded double quotes, you must surround the entire value with single quotes.

```
aws waf-regional update-xss-match-set \
    --xss-match-set-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --change-token {{12cs345-67cd-890b-1cd2-c3a4567d89f1}} \
    --updates '{{Action="DELETE",XssMatchTuple={FieldToMatch={Type="QUERY_STRING"},TextTransformation="URL_DECODE"}}}'
```
Output:

```
{
    "ChangeToken": "12cs345-67cd-890b-1cd2-c3a4567d89f1"
}
```
For more information, see [Working with cross-site scripting match conditions](https://docs.aws.amazon.com/waf/latest/developerguide/classic-web-acl-xss-conditions.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateXssMatchSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/waf-regional/update-xss-match-set.html) in *AWS CLI Command Reference*.
