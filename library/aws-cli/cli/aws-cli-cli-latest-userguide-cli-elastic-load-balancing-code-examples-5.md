---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: create-load-balancer"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: create-load-balancer."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-6.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: create-load-balancer.

## create-load-balancer

<a name="elastic-load-balancing_CreateLoadBalancer_cli_topic"></a>

The following code example shows how to use create-load-balancer.

AWS CLI
Example 1: To create an HTTP load balancer
The following create-load-balancer example creates a load balancer with an HTTP listener in a VPC.

```
aws elb create-load-balancer \
    --load-balancer-name {{my-load-balancer}} \
    --listeners {{"Protocol=HTTP,LoadBalancerPort=80,InstanceProtocol=HTTP,InstancePort=80"}} \
    --subnets {{subnet-15aaab61}} \
    --security-groups {{sg-a61988c3}}
```
Output:

```
{
    "DNSName": "my-load-balancer-1234567890.us-west-2.elb.amazonaws.com"
}
```
The following create-load-balancer example creates a load balancer with an HTTP listener in EC2-Classic.

```
aws elb create-load-balancer \
    --load-balancer-name {{my-load-balancer}} \
    --listeners {{"Protocol=HTTP,LoadBalancerPort=80,InstanceProtocol=HTTP,InstancePort=80"}} \
    --availability-zones {{us-west-2a}} {{us-west-2b}}
```
Output:

```
{
    "DNSName": "my-load-balancer-123456789.us-west-2.elb.amazonaws.com"
}
```
For more information, see [Create an internet-facing Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-getting-started.html) in the *Classic Load Balancers User Guide*.
Example 2: To create an HTTPS load balancer
The following create-load-balancer example creates a load balancer with an HTTPS listener in a VPC.

```
aws elb create-load-balancer \
    --load-balancer-name {{my-load-balancer}} \
    --listeners {{"Protocol=HTTP,LoadBalancerPort=80,InstanceProtocol=HTTP,InstancePort=80"}} {{"Protocol=HTTPS,LoadBalancerPort=443,InstanceProtocol=HTTP,InstancePort=80,SSLCertificateId=arn:aws:iam::123456789012:server-certificate/my-server-cert"}} \
    --subnets {{subnet-15aaab61}} \
    --security-groups {{sg-a61988c3}}
```
Output:

## create-load-balancer (cont. 1)

```
{
    "DNSName": "my-load-balancer-1234567890.us-west-2.elb.amazonaws.com"
}
```
The following create-load-balancer example creates a load balancer with an HTTPS listener in EC2-Classic.

```
aws elb create-load-balancer \
    --load-balancer-name {{my-load-balancer}} \
    --listeners {{"Protocol=HTTP,LoadBalancerPort=80,InstanceProtocol=HTTP,InstancePort=80"}} {{"Protocol=HTTPS,LoadBalancerPort=443,InstanceProtocol=HTTP,InstancePort=80,SSLCertificateId=arn:aws:iam::123456789012:server-certificate/my-server-cert"}} \
    --availability-zones {{us-west-2a}} {{us-west-2b}}
```
Output:

```
{
    "DNSName": "my-load-balancer-123456789.us-west-2.elb.amazonaws.com"
}
```
For more information, see [Create a Classic Load Balancer with an HTTPS listener](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-create-https-ssl-load-balancer.html) in the *Classic Load Balancers User Guide*.
Example 3: To create an internal load balancer
The following create-load-balancer example creates an internal load balancer with an HTTP listener in a VPC.

```
aws elb create-load-balancer \
    --load-balancer-name {{my-load-balancer}} \
    --listeners {{"Protocol=HTTP,LoadBalancerPort=80,InstanceProtocol=HTTP,InstancePort=80"}} \
    --scheme {{internal}} \
    --subnets {{subnet-a85db0df}} \
    --security-groups {{sg-a61988c3}}
```
Output:

```
{
    "DNSName": "internal-my-load-balancer-123456789.us-west-2.elb.amazonaws.com"
}
```
For more information, see [Create an internal Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-create-internal-load-balancer.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [CreateLoadBalancer](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/create-load-balancer.html) in *AWS CLI Command Reference*.
