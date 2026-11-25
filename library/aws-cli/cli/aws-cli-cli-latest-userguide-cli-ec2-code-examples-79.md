---
title: "Amazon EC2 examples using AWS CLI: delete-flow-logs"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: delete-flow-logs."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-78.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-80.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: delete-flow-logs.

## delete-flow-logs

<a name="ec2_DeleteFlowLogs_cli_topic"></a>

The following code example shows how to use delete-flow-logs.

AWS CLI
To delete a flow log
The following delete-flow-logs example deletes the specified flow log.

```
aws ec2 delete-flow-logs \
    --flow-log-ids {{fl-11223344556677889}}
```
Output:

```
{
    "Unsuccessful": []
}
```
For more information, see [Work with flow logs](https://docs.aws.amazon.com/vpc/latest/userguide/working-with-flow-logs.html) in the *Amazon VPC User Guide*.
+  For API details, see [DeleteFlowLogs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-flow-logs.html) in *AWS CLI Command Reference*.

## delete-fpga-image

<a name="ec2_DeleteFpgaImage_cli_topic"></a>

The following code example shows how to use delete-fpga-image.

AWS CLI
To delete an Amazon FPGA image
The following delete-fpga-image example deletes the specified AFI.

```
aws ec2 delete-fpga-image \
    --fpga-image-id {{afi-06b12350a123fbabc}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Specifications for Amazon EC2 accelerated computing instances](https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html) in the *Amazon EC2 Instance Types Guide*.
+  For API details, see [DeleteFpgaImage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-fpga-image.html) in *AWS CLI Command Reference*.

## delete-instance-connect-endpoint

<a name="ec2_DeleteInstanceConnectEndpoint_cli_topic"></a>

The following code example shows how to use delete-instance-connect-endpoint.

AWS CLI
To delete an EC2 Instance Connect Endpoint
The following delete-instance-connect-endpoint example deletes the specified EC2 Instance Connect Endpoint.

```
aws ec2 delete-instance-connect-endpoint \
    --instance-connect-endpoint-id {{eice-03f5e49b83924bbc7}}
```
Output:

```
{
    "InstanceConnectEndpoint": {
        "OwnerId": "123456789012",
        "InstanceConnectEndpointId": "eice-0123456789example",
        "InstanceConnectEndpointArn": "arn:aws:ec2:us-west-2:123456789012:instance-connect-endpoint/eice-0123456789example",
        "State": "delete-in-progress",
        "StateMessage": "",
        "NetworkInterfaceIds": [],
        "VpcId": "vpc-0123abcd",
        "AvailabilityZone": "us-west-2d",
        "CreatedAt": "2023-02-07T12:05:37+00:00",
        "SubnetId": "subnet-0123abcd"
    }
}
```
For more information, see [Remove EC2 Instance Connect Endpoint](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/delete-ec2-instance-connect-endpoint.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DeleteInstanceConnectEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/delete-instance-connect-endpoint.html) in *AWS CLI Command Reference*.
