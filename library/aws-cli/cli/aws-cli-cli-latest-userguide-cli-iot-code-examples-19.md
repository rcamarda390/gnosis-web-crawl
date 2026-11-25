---
title: "AWS IoT examples using AWS CLI: delete-billing-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: delete-billing-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-20.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: delete-billing-group.

## delete-billing-group

<a name="iot_DeleteBillingGroup_cli_topic"></a>

The following code example shows how to use delete-billing-group.

AWS CLI
To delete a billing group
The following delete-billing-group example deletes the specified billing group. You can delete a billing group even if it contains one or more things.

```
aws iot delete-billing-group \
    --billing-group-name {{BillingGroupTwo}}
```
This command produces no output.
For more information, see [Billing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/tagging-iot-billing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [DeleteBillingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-billing-group.html) in *AWS CLI Command Reference*.

## delete-ca-certificate

<a name="iot_DeleteCaCertificate_cli_topic"></a>

The following code example shows how to use delete-ca-certificate.

AWS CLI
To delete a CA certificate
The following delete-ca-certificate example deletes the CA certificate with the specified certificate ID.

```
aws iot delete-ca-certificate \
    --certificate-id {{f4efed62c0142f16af278166f61962501165c4f0536295207426460058cd1467}}
```
This command produces no output.
For more information, see [Manage your CA certificates](https://docs.aws.amazon.com/iot/latest/developerguide/manage-your-CA-certs.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteCaCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-ca-certificate.html) in *AWS CLI Command Reference*.

## delete-certificate

<a name="iot_DeleteCertificate_cli_topic"></a>

The following code example shows how to use delete-certificate.

AWS CLI
To delete a device certificate
The following delete-certificate example deletes the device certificate with the specified ID.

```
aws iot delete-certificate \
    --certificate-id {{c0c57bbc8baaf4631a9a0345c957657f5e710473e3ddbee1428d216d54d53ac9}}
```
This command produces no output.
For more information, see [X.509 client certificates](https://docs.aws.amazon.com/iot/latest/developerguide/x509-client-certs.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-certificate.html) in *AWS CLI Command Reference*.

## delete-custom-metric

<a name="iot_DeleteCustomMetric_cli_topic"></a>

The following code example shows how to use delete-custom-metric.

AWS CLI
To delete a custom metric
The following delete-custom-metric example deletes a custom metric.

```
aws iot delete-custom-metric \
    --metric-name {{batteryPercentage}}
```
This command produces no output.
For more information, see [Custom metrics](https://docs.aws.amazon.com/iot/latest/developerguide/dd-detect-custom-metrics.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [DeleteCustomMetric](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-custom-metric.html) in *AWS CLI Command Reference*.

## delete-dimension

<a name="iot_DeleteDimension_cli_topic"></a>

The following code example shows how to use delete-dimension.

AWS CLI
To delete a dimension
The following delete-dimension example deletes a dimension called TopicFilterForAuthMessages.

```
aws iot delete-dimension \
    --name {{TopicFilterForAuthMessages}}
```
This command produces no output.
For more information, see [Detect Commands](https://docs.aws.amazon.com/iot/latest/developerguide/DetectCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [DeleteDimension](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/delete-dimension.html) in *AWS CLI Command Reference*.
