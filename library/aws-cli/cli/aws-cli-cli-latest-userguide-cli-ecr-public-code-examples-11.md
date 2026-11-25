---
title: "Amazon ECR Public examples using AWS CLI: get-authorization-token (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECR Public examples using AWS CLI: get-authorization-token (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecr-public-code-examples-12.md
---

# Amazon ECR Public examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecr-public_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECR Public examples using AWS CLI: get-authorization-token (cont. 2).

## get-authorization-token (cont. 2)

For more information, see [Registry authentication in Amazon ECR public](https://docs.aws.amazon.com/AmazonECR/latest/public/public-registry-auth.html) in the *Amazon ECR Public User Guide*.
Example 2: To retrieve an authorization token for any Amazon ECR public registry that the IAM principal has access
The following get-authorization-token example gets an authorization token with the AWS CLI and sets it to an environment variable.

```
aws ecr-public get-authorization-token \
    --region {{us-east-1}} \
    --output=text \
    --query '{{authorizationData.authorizationToken}}'
```
Output:
