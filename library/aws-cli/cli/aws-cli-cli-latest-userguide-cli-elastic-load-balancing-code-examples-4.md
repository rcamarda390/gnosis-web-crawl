---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: create-load-balancer-policy (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: create-load-balancer-policy (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-5.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: create-load-balancer-policy (cont. 1).

## create-load-balancer-policy (cont. 1)

```
aws elb create-load-balancer-policy \
    --load-balancer-name {{my-load-balancer}} \
    --policy-name {{my-SSLNegotiation-policy}} \
    --policy-type-name {{SSLNegotiationPolicyType}} \
    --policy-attributes {{AttributeName=Protocol-SSLv3,AttributeValue=true}} {{AttributeName=Protocol-TLSv1.1,AttributeValue=true}} {{AttributeName=DHE-RSA-AES256-SHA256,AttributeValue=true}} {{AttributeName=Server-Defined-Cipher-Order,AttributeValue=true}}
```
This command produces no output.
For more information, see [Update the SSL negotiation configuration of your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/ssl-config-update.html) in the *Classic Load Balancers User Guide*.
Example 4: To create a public key policy
The following create-load-balancer-policy example creates a public key policy.

```
aws elb create-load-balancer-policy \
    --load-balancer-name {{my-load-balancer}} \
    --policy-name {{my-PublicKey-policy}} \
    --policy-type-name {{PublicKeyPolicyType}} \
    --policy-attributes {{AttributeName=PublicKey,AttributeValue=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAwAYUjnfyEyXr1pxjhFWBpMlggUcqoi3kl+dS74kj//c6x7ROtusUaeQCTgIUkayttRDWchuqo1pHC1u+n5xxXnBBe2ejbb2WRsKIQ5rXEeixsjFpFsojpSQKkzhVGI6mJVZBJDVKSHmswnwLBdofLhzvllpovBPTHe+o4haAWvDBALJU0pkSI1FecPHcs2hwxf14zHoXy1e2k36A64nXW43wtfx5qcVSIxtCEOjnYRg7RPvybaGfQ+v6Iaxb/+7J5kEvZhTFQId+bSiJImF1FSUT1W1xwzBZPUbcUkkXDj45vC2s3Z8E+Lk7a3uZhvsQHLZnrfuWjBWGWvZ/MhZYgEXAMPLE}}
```
This command produces no output.
For more information, see [Create a Classic Load Balancer with an HTTPS listener](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-create-https-ssl-load-balancer.html) in the *Classic Load Balancers User Guide*.
Example 5: To create a backend server authentication policy
The following create-load-balancer-policy example creates a backend server authentication policy that enables authentication on your backend instance using a public key policy.

## create-load-balancer-policy (cont. 2)

```
aws elb create-load-balancer-policy \
    --load-balancer-name {{my-load-balancer}} \
    --policy-name {{my-authentication-policy}} \
    --policy-type-name {{BackendServerAuthenticationPolicyType}} \
    --policy-attributes {{AttributeName=PublicKeyPolicyName,AttributeValue=my-PublicKey-policy}}
```
This command produces no output.
For more information, see [Create a Classic Load Balancer with an HTTPS listener](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-create-https-ssl-load-balancer.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [CreateLoadBalancerPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/create-load-balancer-policy.html) in *AWS CLI Command Reference*.
