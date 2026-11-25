---
title: "Amazon EC2 examples using AWS CLI: delete-network-insights-access-scope-analysis"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-network-insights-access-scope-analysis."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-85.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-87.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-network-insights-access-scope-analysis.

## delete-network-insights-access-scope-analysis

<a name="ec2_DeleteNetworkInsightsAccessScopeAnalysis_cli_topic"></a>

The following code example shows how to use delete-network-insights-access-scope-analysis.

AWS CLI
To delete a Network Access Scope analysis
The following delete-network-insights-access-scope-analysis example deletes the specified Network Access Scope analysis.

```
aws ec2 delete-network-insights-access-scope-analysis \
    --network-insights-access-scope-analysis-id {{nisa-01234567891abcdef}}
```
Output:

```
{
    "NetworkInsightsAccessScopeAnalysisId": "nisa-01234567891abcdef"
}
```
For more information, see [Getting started with Network Access Analyzer using the AWS CLI](https://docs.aws.amazon.com/vpc/latest/network-access-analyzer/getting-started-cli.html) in the *Network Access Analyzer Guide*.
+  For API details, see [DeleteNetworkInsightsAccessScopeAnalysis](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-network-insights-access-scope-analysis.html) in *AWS CLI Command Reference*.

## delete-network-insights-access-scope

<a name="ec2_DeleteNetworkInsightsAccessScope_cli_topic"></a>

The following code example shows how to use delete-network-insights-access-scope.

AWS CLI
To delete a Network Access Scope
The following delete-network-insights-access-scope example deletes the specified Network Access Scope.

```
aws ec2 delete-network-insights-access-scope \
    --network-insights-access-scope-id {{nis-123456789abc01234}}
```
Output:

```
{
    "NetworkInsightsAccessScopeId": "nis-123456789abc01234"
}
```
For more information, see [Getting started with Network Access Analyzer using the AWS CLI](https://docs.aws.amazon.com/vpc/latest/network-access-analyzer/getting-started-cli.html) in the *Network Access Analyzer Guide*.
+  For API details, see [DeleteNetworkInsightsAccessScope](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-network-insights-access-scope.html) in *AWS CLI Command Reference*.

## delete-network-insights-analysis

<a name="ec2_DeleteNetworkInsightsAnalysis_cli_topic"></a>

The following code example shows how to use delete-network-insights-analysis.

AWS CLI
To delete a path analysis
The following delete-network-insights-analysis example deletes the specified analysis.

```
aws ec2 delete-network-insights-analysis \
    --network-insights-analysis-id {{nia-02207aa13eb480c7a}}
```
Output:

```
{
    "NetworkInsightsAnalysisId": "nia-02207aa13eb480c7a"
}
```
For more information, see [Getting started using the AWS CLI](https://docs.aws.amazon.com/vpc/latest/reachability/getting-started-cli.html) in the *Reachability Analyzer Guide*.
+  For API details, see [DeleteNetworkInsightsAnalysis](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-network-insights-analysis.html) in *AWS CLI Command Reference*.

## delete-network-insights-path

<a name="ec2_DeleteNetworkInsightsPath_cli_topic"></a>

The following code example shows how to use delete-network-insights-path.

AWS CLI
To delete a path
The following delete-network-insights-path example deletes the specified path. Before you can delete a path, you must delete all its analyses using the delete-network-insights-analysis command.

```
aws ec2 delete-network-insights-path \
    --network-insights-path-id {{nip-0b26f224f1d131fa8}}
```
Output:

```
{
    "NetworkInsightsPathId": "nip-0b26f224f1d131fa8"
}
```
For more information, see [Getting started using the AWS CLI](https://docs.aws.amazon.com/vpc/latest/reachability/getting-started-cli.html) in the *Reachability Analyzer Guide*.
+  For API details, see [DeleteNetworkInsightsPath](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-network-insights-path.html) in *AWS CLI Command Reference*.
