---
title: "Amazon Redshift examples using AWS CLI: describe-reserved-node-offerings"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: describe-reserved-node-offerings."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-20.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-22.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: describe-reserved-node-offerings.

## describe-reserved-node-offerings

<a name="redshift_DescribeReservedNodeOfferings_cli_topic"></a>

The following code example shows how to use describe-reserved-node-offerings.

AWS CLI
To describe reserved node offerings
The following describe-reserved-node-offerings example shows all of the reserved node offerings that are available for purchase.

```
aws redshift describe-reserved-node-offerings
```
Output:

```
{
    "ReservedNodeOfferings": [
        {
            "OfferingType": "Heavy Utilization",
            "FixedPrice": 3000.0,
            "NodeType": "dw.hs1.xlarge",
            "UsagePrice": 0.0,
            "RecurringCharges": [
                {
                    "RecurringChargeAmount": 0.114,
                    "RecurringChargeFrequency": "Hourly"
            } ],
            "Duration": 31536000,
            "ReservedNodeOfferingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        },
        {
            "OfferingType": "Heavy Utilization",
            "FixedPrice": 24000.0,
            "NodeType": "dw.hs1.8xlarge",
            "UsagePrice": 0.0,
            "RecurringCharges": [
                {
                    "RecurringChargeAmount": 0.912,
                    "RecurringChargeFrequency": "Hourly"
            } ],
            "Duration": 31536000,
            "ReservedNodeOfferingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
        }
    ]
}
```
If you want to purchase a reserved node offering, you can call purchase-reserved-node-offering using a valid *ReservedNodeOfferingId*.
For more information, see [Reserved nodes](https://docs.aws.amazon.com/redshift/latest/mgmt/purchase-reserved-node-instance.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DescribeReservedNodeOfferings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-reserved-node-offerings.html) in *AWS CLI Command Reference*.

## describe-reserved-nodes

<a name="redshift_DescribeReservedNodes_cli_topic"></a>

The following code example shows how to use describe-reserved-nodes.

AWS CLI
To describe reserved nodes
The following describe-reserved-nodes example shows a reserved node offering that has been purchased.

```
aws redshift describe-reserved-nodes
```
Output:

```
{
    "ReservedNodes": [
        {
            "OfferingType": "Heavy Utilization",
            "FixedPrice": 3000.0,
            "NodeType": "dw.hs1.xlarge",
            "ReservedNodeId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "UsagePrice": 0.0,
            "RecurringCharges": [
                {
                    "RecurringChargeAmount": 0.21,
                    "RecurringChargeFrequency": "Hourly"
                } ],
            "NodeCount": 1,
            "State": "payment-pending",
            "StartTime": "2013-02-13T17:08:39.051Z",
            "Duration": 31536000,
            "ReservedNodeOfferingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
        }
    ]
}
```
For more information, see [Reserved nodes](https://docs.aws.amazon.com/redshift/latest/mgmt/purchase-reserved-node-instance.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DescribeReservedNodes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-reserved-nodes.html) in *AWS CLI Command Reference*.

## describe-resize

<a name="redshift_DescribeResize_cli_topic"></a>

The following code example shows how to use describe-resize.

AWS CLI
To describe a resize
The following describe-resize example describes the latest resize of a cluster. The request was for 3 nodes of type dw.hs1.8xlarge.

```
aws redshift describe-resize \
    --cluster-identifier {{mycluster}}
```
Output:

```
{
    "Status": "NONE",
    "TargetClusterType": "multi-node",
    "TargetNodeType": "dw.hs1.8xlarge",
    "TargetNumberOfNodes": 3
}
```
For more information, see [Resizing a cluster](https://docs.aws.amazon.com/redshift/latest/mgmt/resizing-cluster.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DescribeResize](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/describe-resize.html) in *AWS CLI Command Reference*.
