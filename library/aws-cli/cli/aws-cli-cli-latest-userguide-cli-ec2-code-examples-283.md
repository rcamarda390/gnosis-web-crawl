---
title: "Amazon EC2 examples using AWS CLI: modify-vpc-endpoint-service-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-vpc-endpoint-service-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-282.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-284.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-vpc-endpoint-service-configuration.

## modify-vpc-endpoint-service-configuration

<a name="ec2_ModifyVpcEndpointServiceConfiguration_cli_topic"></a>

The following code example shows how to use modify-vpc-endpoint-service-configuration.

AWS CLI
To modify an endpoint service configuration
The following modify-vpc-endpoint-service-configuration example changes the acceptance requirement for the specified endpoint service.

```
aws ec2 modify-vpc-endpoint-service-configuration \
    --service-id {{vpce-svc-09222513e6e77dc86}} \
    --no-acceptance-required
```
Output:

```
{
    "Return": true
}
```
For more information, see [Configure an endpoint service](https://docs.aws.amazon.com/vpc/latest/privatelink/configure-endpoint-service.html) in the *AWS PrivateLink User Guide*.
+  For API details, see [ModifyVpcEndpointServiceConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-vpc-endpoint-service-configuration.html) in *AWS CLI Command Reference*.

## modify-vpc-endpoint-service-payer-responsibility

<a name="ec2_ModifyVpcEndpointServicePayerResponsibility_cli_topic"></a>

The following code example shows how to use modify-vpc-endpoint-service-payer-responsibility.

AWS CLI
To modify the payer responsibility
The following modify-vpc-endpoint-service-payer-responsibility example modifies the payer responsibility of the specified endpoint service.

```
aws ec2 modify-vpc-endpoint-service-payer-responsibility \
    --service-id {{vpce-svc-071afff70666e61e0}} \
    --payer-responsibility {{ServiceOwner}}
```
This command produces no output.
For more information, see [Configure an endpoint service](https://docs.aws.amazon.com/vpc/latest/privatelink/configure-endpoint-service.html) in the *AWS PrivateLink User Guide*.
+  For API details, see [ModifyVpcEndpointServicePayerResponsibility](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-vpc-endpoint-service-payer-responsibility.html) in *AWS CLI Command Reference*.

## modify-vpc-endpoint-service-permissions

<a name="ec2_ModifyVpcEndpointServicePermissions_cli_topic"></a>

The following code example shows how to use modify-vpc-endpoint-service-permissions.

AWS CLI
To modify endpoint service permissions
The following modify-vpc-endpoint-service-permissions example adds permission for an AWS account to connect to the specified endpoint service.

```
aws ec2 modify-vpc-endpoint-service-permissions \
    --service-id {{vpce-svc-03d5ebb7d9579a2b3}} \
    --add-allowed-principals '{{["arn:aws:iam::123456789012:root"]}}'
```
Output:

```
{
    "ReturnValue": true
}
```
The following modify-vpc-endpoint-service-permissions example adds permission for a specific IAM user (admin) to connect to the specified endpoint service.

```
aws ec2 modify-vpc-endpoint-service-permissions \
    --service-id {{vpce-svc-03d5ebb7d9579a2b3}} \
    --add-allowed-principals '{{["arn:aws:iam::123456789012:user/admin"]}}'
```
For more information, see [Configure an endpoint service](https://docs.aws.amazon.com/vpc/latest/privatelink/configure-endpoint-service.html#add-remove-permissions) in the *AWS PrivateLink User Guide*.
+  For API details, see [ModifyVpcEndpointServicePermissions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-vpc-endpoint-service-permissions.html) in *AWS CLI Command Reference*.
