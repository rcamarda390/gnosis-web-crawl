---
title: "AWS WAF Classic examples using AWS CLI: update-sql-injection-match-set"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_waf_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS WAF Classic examples using AWS CLI: update-sql-injection-match-set."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-waf-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-waf-code-examples-2.md
---

# AWS WAF Classic examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_waf_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS WAF Classic examples using AWS CLI: update-sql-injection-match-set.

## update-sql-injection-match-set

<a name="waf_UpdateSqlInjectionMatchSet_cli_topic"></a>

The following code example shows how to use update-sql-injection-match-set.

AWS CLI
To update a SQL Injection Match Set
The following update-sql-injection-match-set example deletes a SqlInjectionMatchTuple object (filters) in a SQL injection match set.

```
aws waf update-sql-injection-match-set \
    --sql-injection-match-set-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --change-token {{12cs345-67cd-890b-1cd2-c3a4567d89f1}} \
    --updates Action="DELETE",SqlInjectionMatchTuple={FieldToMatch={Type="QUERY_STRING"},TextTransformation="URL_DECODE"}
```
Output:

```
{
    "ChangeToken": "12cs345-67cd-890b-1cd2-c3a4567d89f1"
}
```
For more information, see [Working with SQL injection match conditions](https://docs.aws.amazon.com/waf/latest/developerguide/classic-web-acl-sql-conditions.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateSqlInjectionMatchSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/waf/update-sql-injection-match-set.html) in *AWS CLI Command Reference*.

## update-web-acl

<a name="waf_UpdateWebAcl_cli_topic"></a>

The following code example shows how to use update-web-acl.

AWS CLI
To update a web ACL
The following update-web-acl example deletes an ActivatedRule object in a WebACL.

```
aws waf update-web-acl \
    --web-acl-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --change-token {{12cs345-67cd-890b-1cd2-c3a4567d89f1}} \
    --updates Action="DELETE",ActivatedRule='{Priority=1,RuleId="WAFRule-1-Example",Action={Type="ALLOW"},Type="REGULAR"}'
```
Output:

```
{
    "ChangeToken": "12cs345-67cd-890b-1cd2-c3a4567d89f1"
}
```
For more information, see [Working with Web ACLs](https://docs.aws.amazon.com/waf/latest/developerguide/classic-web-acl-working-with.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateWebAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/waf/update-web-acl.html) in *AWS CLI Command Reference*.

## update-xss-match-set

<a name="waf_UpdateXssMatchSet_cli_topic"></a>

The following code example shows how to use update-xss-match-set.

AWS CLI
To update an XSSMatchSet
The following update-xss-match-set example deletes an XssMatchTuple object (filters) in an XssMatchSet.

```
aws waf update-xss-match-set \
    --xss-match-set-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --change-token {{12cs345-67cd-890b-1cd2-c3a4567d89f1}} \
    --updates Action="DELETE",XssMatchTuple={FieldToMatch={Type="QUERY_STRING"},TextTransformation="URL_DECODE"}
```
Output:

```
{
    "ChangeToken": "12cs345-67cd-890b-1cd2-c3a4567d89f1"
}
```
For more information, see [Working with cross-site scripting match conditions](https://docs.aws.amazon.com/waf/latest/developerguide/classic-web-acl-xss-conditions.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateXssMatchSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/waf/update-xss-match-set.html) in *AWS CLI Command Reference*.
