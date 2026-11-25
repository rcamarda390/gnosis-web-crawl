---
title: "AWS WAF Classic examples using AWS CLI: update-ip-set"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_waf_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS WAF Classic examples using AWS CLI: update-ip-set."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-waf-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-waf-code-examples-3.md
---

# AWS WAF Classic examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_waf_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS WAF Classic examples using AWS CLI: update-ip-set.

## update-ip-set

<a name="waf_UpdateIpSet_cli_topic"></a>

The following code example shows how to use update-ip-set.

AWS CLI
To update an IP set
The following update-ip-set example updates an IPSet with an IPv4 address and deletes an IPv6 address.

```
aws waf update-ip-set \
    --ip-set-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --change-token {{12cs345-67cd-890b-1cd2-c3a4567d89f1}} \
    --updates Action="INSERT",IPSetDescriptor={Type="IPV4",Value="12.34.56.78/16"} Action="DELETE",IPSetDescriptor={Type="IPV6",Value="1111:0000:0000:0000:0000:0000:0000:0111/128"}
```
Output:

```
{
    "ChangeToken": "12cs345-67cd-890b-1cd2-c3a4567d89f1"
}
```
Alternatively, you can use a JSON file to specify the input, as shown in the following example.

```
aws waf update-ip-set \
    --ip-set-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --change-token {{12cs345-67cd-890b-1cd2-c3a4567d89f1}} \
    --updates {{file://change.json}}
```
Contents of change.json:

```
[
    {
        "Action": "INSERT",
        "IPSetDescriptor": {
            "Type": "IPV4",
            "Value": "12.34.56.78/16"
        }
    },
    {
        "Action": "DELETE",
        "IPSetDescriptor": {
            "Type": "IPV6",
            "Value": "1111:0000:0000:0000:0000:0000:0000:0111/128"
        }
    }
]
```
Output:

```
{
    "ChangeToken": "12cs345-67cd-890b-1cd2-c3a4567d89f1"
}
```
For more information, see [Working with IP match conditions](https://docs.aws.amazon.com/waf/latest/developerguide/classic-web-acl-ip-conditions.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateIpSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/waf/update-ip-set.html) in *AWS CLI Command Reference*.

## update-rule

<a name="waf_UpdateRule_cli_topic"></a>

The following code example shows how to use update-rule.

AWS CLI
To update a rule
The following update-rule example deletes a Predicate object in a rule.

```
aws waf update-rule \
    --rule-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --change-token {{12cs345-67cd-890b-1cd2-c3a4567d89f1}} \
    --updates Action="DELETE",Predicate={Negated=false,Type="ByteMatch",DataId="MyByteMatchSetID"}
```
Output:

```
{
    "ChangeToken": "12cs345-67cd-890b-1cd2-c3a4567d89f1"
}
```
For more information, see [Working with rules](https://docs.aws.amazon.com/waf/latest/developerguide/classic-web-acl-rules.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/waf/update-rule.html) in *AWS CLI Command Reference*.

## update-size-constraint-set

<a name="waf_UpdateSizeConstraintSet_cli_topic"></a>

The following code example shows how to use update-size-constraint-set.

AWS CLI
To update a size constraint set
The following update-size-constraint-set example deletes a SizeConstraint object (filters) in a size constraint set.

```
aws waf update-size-constraint-set \
    --size-constraint-set-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --change-token {{12cs345-67cd-890b-1cd2-c3a4567d89f1}} \
    --updates Action="DELETE",SizeConstraint={FieldToMatch={Type="QUERY_STRING"},TextTransformation="NONE",ComparisonOperator="GT",Size=0}
```
Output:

```
{
    "ChangeToken": "12cs345-67cd-890b-1cd2-c3a4567d89f1"
}
```
For more information, see [Working with size constraint conditions](https://docs.aws.amazon.com/waf/latest/developerguide/classic-web-acl-size-conditions.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateSizeConstraintSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/waf/update-size-constraint-set.html) in *AWS CLI Command Reference*.
