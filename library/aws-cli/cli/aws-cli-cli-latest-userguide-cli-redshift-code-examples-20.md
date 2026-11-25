---
title: "Amazon Redshift examples using AWS CLI: describe-node-configuration-options"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: describe-node-configuration-options."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-21.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: describe-node-configuration-options.

## describe-node-configuration-options

<a name="redshift_DescribeNodeConfigurationOptions_cli_topic"></a>

The following code example shows how to use describe-node-configuration-options.

AWS CLI
To describe node configuration options
The following describe-node-configuration-options example displays the properties of possible node configurations such as node type, number of nodes, and disk usage for the specified cluster snapshot.

```
aws redshift describe-node-configuration-options \
    --action-type {{restore-cluster}} \
    --snapshot-identifier {{rs:mycluster-2019-12-09-16-42-43}}
```
Output:

```
{
    "NodeConfigurationOptionList": [
        {
            "NodeType": "dc2.large",
            "NumberOfNodes": 2,
            "EstimatedDiskUtilizationPercent": 19.61
        },
        {
            "NodeType": "dc2.large",
            "NumberOfNodes": 4,
            "EstimatedDiskUtilizationPercent": 9.96
        },
        {
            "NodeType": "ds2.xlarge",
            "NumberOfNodes": 2,
            "EstimatedDiskUtilizationPercent": 1.53
        },
        {
            "NodeType": "ds2.xlarge",
            "NumberOfNodes": 4,
            "EstimatedDiskUtilizationPercent": 0.78
        }
    ]
}
```
For more information, see [Purchasing Amazon Redshift Reserved Nodes](https://docs.aws.amazon.com/redshift/latest/mgmt/purchase-reserved-node-instance.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [DescribeNodeConfigurationOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-node-configuration-options.html) in *AWS CLI Command Reference*.

## describe-orderable-cluster-options

<a name="redshift_DescribeOrderableClusterOptions_cli_topic"></a>

The following code example shows how to use describe-orderable-cluster-options.

AWS CLI
To describe all orderable cluster options
The following describe-orderable-cluster-options example returns descriptions of all orderable cluster options. By default, the output is in JSON format.

```
aws redshift describe-orderable-cluster-options
```
Output:

```
{
    "OrderableClusterOptions": [
        {
            "NodeType": "dw.hs1.8xlarge",
            "AvailabilityZones": [
                { "Name": "us-west-2a" },
                { "Name": "us-west-2b" },
                { "Name": "us-west-2c" } ],
            "ClusterVersion": "1.0",
            "ClusterType": "multi-node"
        },
        {
            "NodeType": "dw.hs1.xlarge",
            "AvailabilityZones": [
                { "Name": "us-west-2a" },
                { "Name": "us-west-2b" },
                { "Name": "us-west-2c" } ],
            "ClusterVersion": "1.0",
            "ClusterType": "multi-node"
        },
        {
            "NodeType": "dw.hs1.xlarge",
            "AvailabilityZones": [
                { "Name": "us-west-2a" },
                { "Name": "us-west-2b" },
                { "Name": "us-west-2c" } ],
            "ClusterVersion": "1.0",
            "ClusterType": "single-node"
        } ]
}
```
You can also obtain the same information in text format using the --output text option.

```
aws redshift describe-orderable-cluster-options \
    --output {{text}}
```
Output:

## describe-orderable-cluster-options (cont. 1)

```
dw.hs1.8xlarge      1.0     multi-node
us-west-2a
us-west-2b
us-west-2c
dw.hs1.xlarge       1.0     multi-node
us-west-2a
us-west-2b
us-west-2c
dw.hs1.xlarge       1.0     single-node
us-west-2a
us-west-2b
us-west-2c
```
For more information, see [Amazon Redshift provisioned clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DescribeOrderableClusterOptions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-orderable-cluster-options.html) in *AWS CLI Command Reference*.
