---
title: "AWS WAFV2 examples using AWS CLI: update-rule-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_wafv2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS WAFV2 examples using AWS CLI: update-rule-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-wafv2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-wafv2-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-wafv2-code-examples-19.md
---

# AWS WAFV2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_wafv2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS WAFV2 examples using AWS CLI: update-rule-group.

## update-rule-group

<a name="wafv2_UpdateRuleGroup_cli_topic"></a>

The following code example shows how to use update-rule-group.

AWS CLI
To update a custom rule group
The following update-rule-group example changes the visibility configuration for an existing custom rule group. This call requires an ID, which you can obtain from the call, list-rule-groups, and a lock token which you can obtain from the calls, list-rule-groups and get-rule-group. This call also returns a lock token that you can use for a subsequent update.

```
aws wafv2 update-rule-group \
    --name {{TestRuleGroup}} \
    --scope {{REGIONAL}} \
    --id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --lock-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --visibility-config {{SampledRequestsEnabled=false,CloudWatchMetricsEnabled=false,MetricName=TestMetricsForRuleGroup}}
```
Output:

```
{
    "NextLockToken": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
}
```
For more information, see [Managing Your Own Rule Groups](https://docs.aws.amazon.com/waf/latest/developerguide/waf-user-created-rule-groups.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [UpdateRuleGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/wafv2/update-rule-group.html) in *AWS CLI Command Reference*.

## update-web-acl

<a name="wafv2_UpdateWebAcl_cli_topic"></a>

The following code example shows how to use update-web-acl.

AWS CLI
To update a web ACL
The following update-web-acl example changes settings for an existing web ACL. This call requires an ID, which you can obtain from the call, list-web-acls, and a lock token and other settings, which you can obtain from the call get-web-acl. This call also returns a lock token that you can use for a subsequent update. The --cli-binary-format raw-in-base64-out option lets you specify the SearchString value as plain text instead of base64.

```
aws wafv2 update-web-acl \
    --name {{TestWebAcl}} \
    --scope {{REGIONAL}} \
    --id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --lock-token {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --default-action {{Block={}}} \
    --visibility-config {{SampledRequestsEnabled=false,CloudWatchMetricsEnabled=false,MetricName=NewMetricTestWebAcl}} \
    --rules {{file://waf-rule.json}} \
    --cli-binary-format {{raw-in-base64-out}}
```
Contents of waf-rule.json:
