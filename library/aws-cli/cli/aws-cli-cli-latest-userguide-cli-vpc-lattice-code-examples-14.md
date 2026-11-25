---
title: "VPC Lattice examples using AWS CLI: put-auth-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use VPC Lattice examples using AWS CLI: put-auth-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-vpc-lattice-code-examples-13.md
---

# VPC Lattice examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_vpc-lattice_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VPC Lattice examples using AWS CLI: put-auth-policy.

## put-auth-policy

<a name="vpc-lattice_PutAuthPolicy_cli_topic"></a>

The following code example shows how to use put-auth-policy.

AWS CLI
To create an auth policy for a service
The following put-auth-policy example grants access to requests from any authenticated principal that uses the specified IAM role. The resource is the ARN of the service to which the policy is attached.

```
aws vpc-lattice put-auth-policy \
    --resource-identifier {{svc-0285b53b2eEXAMPLE}} \
    --policy {{file://auth-policy.json}}
```
Contents of auth-policy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::123456789012:role/my-clients"
            },
            "Action": "vpc-lattice-svcs:Invoke",
            "Resource": "arn:aws:vpc-lattice:us-west-2:123456789012:service/svc-0285b53b2eEXAMPLE"
        }
    ]
}
```
Output:

```
{
    "policy": "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:role/my-clients\"},\"Action\":\"vpc-lattice-svcs:Invoke\",\"Resource\":\"arn:aws:vpc-lattice:us-west-2:123456789012:service/svc-0285b53b2eEXAMPLE\"}]}",
    "state": "Active"
}
```
For more information, see [Auth policies](https://docs.aws.amazon.com/vpc-lattice/latest/ug/auth-policies.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [PutAuthPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/put-auth-policy.html) in *AWS CLI Command Reference*.

## register-targets

<a name="vpc-lattice_RegisterTargets_cli_topic"></a>

The following code example shows how to use register-targets.

AWS CLI
To register a target
The following register-targets example registers the specified targets with the specified target group.

```
aws vpc-lattice register-targets \
    --targets {{id=i-047b3c9078EXAMPLE}} {{id=i-07dd579bc5EXAMPLE}} \
    --target-group-identifier {{tg-0eaa4b9ab4EXAMPLE}}
```
Output:

```
{
    "successful": [
        {
            "id": "i-07dd579bc5EXAMPLE",
            "port": 443
        }
    ],
    "unsuccessful": [
        {
            "failureCode": "UnsupportedTarget",
            "failureMessage": "Instance targets must be in the same VPC as their target group",
            "id": "i-047b3c9078EXAMPLE",
            "port": 443
        }
    ]
}
```
For more information, see [Register targets](https://docs.aws.amazon.com/vpc-lattice/latest/ug/register-targets.html) in the *Amazon VPC Lattice User Guide*.
+  For API details, see [RegisterTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/vpc-lattice/register-targets.html) in *AWS CLI Command Reference*.
