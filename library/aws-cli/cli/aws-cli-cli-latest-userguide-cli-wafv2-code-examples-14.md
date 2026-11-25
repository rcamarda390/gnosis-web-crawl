---
title: "AWS WAFV2 examples using AWS CLI: list-ip-sets"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_wafv2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS WAFV2 examples using AWS CLI: list-ip-sets."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-wafv2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-wafv2-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-wafv2-code-examples-15.md
---

# AWS WAFV2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_wafv2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS WAFV2 examples using AWS CLI: list-ip-sets.

## list-ip-sets

<a name="wafv2_ListIpSets_cli_topic"></a>

The following code example shows how to use list-ip-sets.

AWS CLI
To retrieve a list of IP sets
The following list-ip-sets example retrieves all IP sets for the account that have regional scope.

```
aws wafv2 list-ip-sets \
    --scope {{REGIONAL}}
```
Output:

```
{
    "IPSets":[
        {
            "ARN":"arn:aws:wafv2:us-west-2:123456789012:regional/ipset/testip/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Description":"",
            "Name":"testip",
            "LockToken":"a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Id":"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111  "
        }
    ],
    "NextMarker":"testip"
}
```
For more information, see [IP Sets and Regex Pattern Sets](https://docs.aws.amazon.com/waf/latest/developerguide/waf-referenced-set-managing.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [ListIpSets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/wafv2/list-ip-sets.html) in *AWS CLI Command Reference*.

## list-logging-configurations

<a name="wafv2_ListLoggingConfigurations_cli_topic"></a>

The following code example shows how to use list-logging-configurations.

AWS CLI
To retrieve a list of all logging configurations for a region
The following list-logging-configurations example retrieves all logging configurations for web ACLs that are scoped for regional use in the us-west-2 region.

```
aws wafv2 list-logging-configurations \
    --scope {{REGIONAL}}
```
Output:

```
{
    "LoggingConfigurations":[
        {
            "ResourceArn":"arn:aws:wafv2:us-west-2:123456789012:regional/webacl/test-2/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "RedactedFields":[
                {
                    "QueryString":{

                    }
                }
            ],
            "LogDestinationConfigs":[
                "arn:aws:firehose:us-west-2:123456789012:deliverystream/aws-waf-logs-test"
            ]
        },
        {
            "ResourceArn":"arn:aws:wafv2:us-west-2:123456789012:regional/webacl/test/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "RedactedFields":[
                {
                    "Method":{

                    }
                }
            ],
            "LogDestinationConfigs":[
                "arn:aws:firehose:us-west-2:123456789012:deliverystream/aws-waf-logs-custom-transformation"
            ]
        }
    ]
}
```
For more information, see [Logging Web ACL Traffic Information](https://docs.aws.amazon.com/waf/latest/developerguide/logging.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [ListLoggingConfigurations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/wafv2/list-logging-configurations.html) in *AWS CLI Command Reference*.

## list-regex-pattern-sets

<a name="wafv2_ListRegexPatternSets_cli_topic"></a>

The following code example shows how to use list-regex-pattern-sets.

AWS CLI
To retrieve a list of regex pattern sets
The following list-regex-pattern-sets example retrieves all regex pattern sets for the account that are defined in the region us-west-2.

```
aws wafv2 list-regex-pattern-sets \
    --scope {{REGIONAL}}
```
Output:

```
{
    "NextMarker":"regexPatterSet01",
    "RegexPatternSets":[
        {
            "ARN":"arn:aws:wafv2:us-west-2:123456789012:regional/regexpatternset/regexPatterSet01/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Description":"Test web-acl",
            "Name":"regexPatterSet01",
            "LockToken":"a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Id":"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        }
    ]
}
```
For more information, see [IP Sets and Regex Pattern Sets](https://docs.aws.amazon.com/waf/latest/developerguide/waf-referenced-set-managing.html) in the *AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide*.
+  For API details, see [ListRegexPatternSets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/wafv2/list-regex-pattern-sets.html) in *AWS CLI Command Reference*.
