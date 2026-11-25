---
title: "Amazon EKS examples using AWS CLI: describe-addon-versions (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EKS examples using AWS CLI: describe-addon-versions (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-20.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-eks-code-examples-22.md
---

# Amazon EKS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_eks_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EKS examples using AWS CLI: describe-addon-versions (cont. 2).

## describe-addon-versions (cont. 2)

For more information, see [Managing Amazon EKS add-ons - Creating an add-on](https://docs.aws.amazon.com/eks/latest/userguide/creating-an-add-on.html) in the *Amazon EKS User Guide*.
Example 2: To list all the available addons for specified Kubernetes version supported for EKS
The following describe-addon-versions example list all the available addons for specified Kubernetes version supported for EKS.

```
aws eks describe-addon-versions  \
    --kubernetes-version=1.26 \
    --query '{{sort_by(addons  &owner)[].{publisher: publisher, owner: owner, addonName: addonName, type: type}}}' \
    --output {{table}}
```
Output:
