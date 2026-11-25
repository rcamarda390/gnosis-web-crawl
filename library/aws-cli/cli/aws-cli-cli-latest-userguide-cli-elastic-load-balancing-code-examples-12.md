---
title: "Elastic Load Balancing - Version 1 examples using AWS CLI: describe-load-balancers (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Elastic Load Balancing - Version 1 examples using AWS CLI: describe-load-balancers (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elastic-load-balancing-code-examples-13.md
---

# Elastic Load Balancing - Version 1 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elastic-load-balancing_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Elastic Load Balancing - Version 1 examples using AWS CLI: describe-load-balancers (cont. 2).

## describe-load-balancers (cont. 2)

For more information, see [What is a Classic Load Balancer?](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/introduction.html) in the *Classic Load Balancers User Guide*.
Example 2: To describe one of your load balancers
The following describe-load-balancers example describes the specified load balancer.

```
aws elb describe-load-balancers \
    --load-balancer-names {{my-load-balancer}}
```
The following example response is for an HTTPS load balancer in a VPC.
Output:

## describe-load-balancers (cont. 3)

```
{
    "LoadBalancerDescriptions": [
        {
            "Subnets": [
                "subnet-15aaab61"
            ],
            "CanonicalHostedZoneNameID": "Z3DZXE0EXAMPLE",
            "CanonicalHostedZoneName": "my-load-balancer-1234567890.us-west-2.elb.amazonaws.com",
            "ListenerDescriptions": [
                {
                    "Listener": {
                        "InstancePort": 80,
                        "LoadBalancerPort": 80,
                        "Protocol": "HTTP",
                        "InstanceProtocol": "HTTP"
                    },
                    "PolicyNames": []
                },
                {
                    "Listener": {
                        "InstancePort": 443,
                        "SSLCertificateId": "arn:aws:iam::123456789012:server-certificate/my-server-cert",
                        "LoadBalancerPort": 443,
                        "Protocol": "HTTPS",
                        "InstanceProtocol": "HTTPS"
                    },
                    "PolicyNames": [
                        "ELBSecurityPolicy-2015-03"
                    ]
                }
            ],
            "HealthCheck": {
                "HealthyThreshold": 2,
                "Interval": 30,
                "Target": "HTTP:80/png",
                "Timeout": 3,
                "UnhealthyThreshold": 2
            },
            "VPCId": "vpc-a01106c2",
            "BackendServerDescriptions": [
                {
                    "InstancePort": 80,
                    "PolicyNames": [
                        "my-ProxyProtocol-policy"
                    ]
                }
            ],
            "Instances": [
                {
                    "InstanceId": "i-207d9717"
                },
                {
                    "InstanceId": "i-afefb49b"
                }
            ],
            "DNSName": "my-load-balancer-1234567890.us-west-2.elb.amazonaws.com",
            "SecurityGroups": [
                "sg-a61988c3"
            ],
            "Policies": {
                "LBCookieStickinessPolicies": [
                    {
                        "PolicyName": "my-duration-cookie-policy",
                        "CookieExpirationPeriod": 60
                    }
                ],
                "AppCookieStickinessPolicies": [],
                "OtherPolicies": [
                    "my-PublicKey-policy",
                    "my-authentication-policy",
                    "my-SSLNegotiation-policy",
                    "my-ProxyProtocol-policy",
                    "ELBSecurityPolicy-2015-03"
                ]
            },
            "LoadBalancerName": "my-load-balancer",
            "CreatedTime": "2015-03-19T03:24:02.650Z",
            "AvailabilityZones": [
                "us-west-2a"
            ],
            "Scheme": "internet-facing",
            "SourceSecurityGroup": {
                "OwnerAlias": "123456789012",
                "GroupName": "my-elb-sg"
            }
        }
    ]
}
```

## describe-load-balancers (cont. 4)

For more information, see [What is a Classic Load Balancer?](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/introduction.html) in the *Classic Load Balancers User Guide*.
+  For API details, see [DescribeLoadBalancers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elb/describe-load-balancers.html) in *AWS CLI Command Reference*.
