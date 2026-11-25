---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: describe-load-balancer-attributes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: describe-load-balancer-attributes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-9.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: describe-load-balancer-attributes.

## describe-load-balancer-attributes

<a name="elastic-load-balancing_DescribeLoadBalancerAttributes_cli_topic"></a>

The following code example shows how to use describe-load-balancer-attributes.

AWS CLI
To describe the attributes of a load balancer
The following describe-load-balancer-attributes example describes the attributes of the specified load balancer.

```
aws elb describe-load-balancer-attributes \
    --load-balancer-name {{my-load-balancer}}
```
Output:

```
{
    "LoadBalancerAttributes": {
        "ConnectionDraining": {
            "Enabled": false,
            "Timeout": 300
        },
        "CrossZoneLoadBalancing": {
            "Enabled": true
        },
        "ConnectionSettings": {
            "IdleTimeout": 30
        },
        "AccessLog": {
            "Enabled": false
        }
    }
}
```
For more information, see [Configure your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-configure-load-balancer.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [DescribeLoadBalancerAttributes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/describe-load-balancer-attributes.html) in *AWS CLI Command Reference*.

## describe-load-balancer-policies

<a name="elastic-load-balancing_DescribeLoadBalancerPolicies_cli_topic"></a>

The following code example shows how to use describe-load-balancer-policies.

AWS CLI
Example 1: To describe all policies associated with a load balancer
The following describe-load-balancer-policies example describes all of the policies associated with the specified load balancer.

```
aws elb describe-load-balancer-policies \
    --load-balancer-name {{my-load-balancer}}
```
Output:

```
{
    "PolicyDescriptions": [
        {
            "PolicyAttributeDescriptions": [
                {
                    "AttributeName": "ProxyProtocol",
                    "AttributeValue": "true"
                }
            ],
            "PolicyName": "my-ProxyProtocol-policy",
            "PolicyTypeName": "ProxyProtocolPolicyType"
        },
        {
            "PolicyAttributeDescriptions": [
                {
                    "AttributeName": "CookieName",
                    "AttributeValue": "my-app-cookie"
                }
            ],
            "PolicyName": "my-app-cookie-policy",
            "PolicyTypeName": "AppCookieStickinessPolicyType"
        },
        {
            "PolicyAttributeDescriptions": [
                {
                    "AttributeName": "CookieExpirationPeriod",
                    "AttributeValue": "60"
                }
            ],
            "PolicyName": "my-duration-cookie-policy",
            "PolicyTypeName": "LBCookieStickinessPolicyType"
        }
    ]
}
```
For more information, see [Configure your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-configure-load-balancer.html) in the *Classic Load Balancers User Guide*.
Example 2: To describe a specific policy associated with a load balancer
The following describe-load-balancer-policies example describes the specified policy associated with the specified load balancer.
