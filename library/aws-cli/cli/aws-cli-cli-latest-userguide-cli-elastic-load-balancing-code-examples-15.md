---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: remove-tags"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: remove-tags."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-16.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: remove-tags.

## remove-tags

<a name="elastic-load-balancing_RemoveTags_cli_topic"></a>

The following code example shows how to use remove-tags.

AWS CLI
To remove tags from a load balancer
The following remove-tags example removes a tag from the specified load balancer.

```
aws elb remove-tags \
    --load-balancer-names {{my-load-balancer}} \
    --tags {{project}}
```
This command produces no output.
For more information, see [Tag your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/add-remove-tags.html) in the *Classic Load Balancers Guide*.
+  For API details, see [RemoveTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/remove-tags.html) in *AWS CLI Command Reference*.

## set-load-balancer-listener-ssl-certificate

<a name="elastic-load-balancing_SetLoadBalancerListenerSslCertificate_cli_topic"></a>

The following code example shows how to use set-load-balancer-listener-ssl-certificate.

AWS CLI
To update the SSL certificate for an HTTPS load balancer
The following set-load-balancer-listener-ssl-certificate example replaces the existing SSL certificate for the specified HTTPS load balancer.

```
aws elb set-load-balancer-listener-ssl-certificate \
    --load-balancer-name {{my-load-balancer}} \
    --load-balancer-port {{443}} \
    --ssl-certificate-id {{arn:aws:iam::123456789012:server-certificate/new-server-cert}}
```
This command produces no output.
For more information, see [Replace the SSL certificate for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-update-ssl-cert.html) in the *Classic Load Balancers Guide*.
+  For API details, see [SetLoadBalancerListenerSslCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/set-load-balancer-listener-ssl-certificate.html) in *AWS CLI Command Reference*.

## set-load-balancer-policies-for-backend-server

<a name="elastic-load-balancing_SetLoadBalancerPoliciesForBackendServer_cli_topic"></a>

The following code example shows how to use set-load-balancer-policies-for-backend-server.

AWS CLI
Example 1: To replace the policies associated with a port for a backend instance
The following set-load-balancer-policies-for-backend-server example replaces the policies that are currently associated with the specified port.

```
aws elb set-load-balancer-policies-for-backend-server \
    --load-balancer-name {{my-load-balancer}} \
    --instance-port {{80}} \
    --policy-names {{my-ProxyProtocol-policy}}
```
This command produces no output.
For more information, see [Configure proxy protocol for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/enable-proxy-protocol.html) in the *Classic Load Balancers Guide*.
Example 2: To remove all policies that are currently associated with a port on your backend instance
The following set-load-balancer-policies-for-backend-server example removes all policies associated with the specified port.

```
aws elb set-load-balancer-policies-for-backend-server \
    --load-balancer-name {{my-load-balancer}} \
    --instance-port {{80}} \
    --policy-names {{[]}}
```
This command produces no output.
To confirm that the policies are removed, use the describe-load-balancer-policies command.
For more information, see [Configure proxy protocol for your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/enable-proxy-protocol.html) in the *Classic Load Balancers Guide*.
+  For API details, see [SetLoadBalancerPoliciesForBackendServer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/set-load-balancer-policies-for-backend-server.html) in *AWS CLI Command Reference*.
