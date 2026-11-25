---
title: "AWS IoT examples using AWS CLI: update-billing-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: update-billing-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-71.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-73.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: update-billing-group.

## update-billing-group

<a name="iot_UpdateBillingGroup_cli_topic"></a>

The following code example shows how to use update-billing-group.

AWS CLI
To update information about a billing group
The following update-billing-group example updates the description for the specified billing group.

```
aws iot update-billing-group \
    --billing-group-name {{GroupOne}} \
    --billing-group-properties "billingGroupDescription=\"Primary bulb billing group\""
```
Output:

```
{
    "version": 2
}
```
For more information, see [Billing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/tagging-iot-billing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [UpdateBillingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-billing-group.html) in *AWS CLI Command Reference*.

## update-ca-certificate

<a name="iot_UpdateCaCertificate_cli_topic"></a>

The following code example shows how to use update-ca-certificate.

AWS CLI
To update a certificate authority (CA) certificate
The following update-ca-certificate example sets the specified CA certificate to ACTIVE status.

```
aws iot update-ca-certificate \
    --certificate-id {{f4efed62c0142f16af278166f61962501165c4f0536295207426460058cd1467}} \
    --new-status {{ACTIVE}}
```
This command produces no output.
For more information, see [Manage your CA certificates](https://docs.aws.amazon.com/iot/latest/developerguide/manage-your-CA-certs.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [UpdateCaCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-ca-certificate.html) in *AWS CLI Command Reference*.

## update-certificate

<a name="iot_UpdateCertificate_cli_topic"></a>

The following code example shows how to use update-certificate.

AWS CLI
To update a device certificate
The following update-certificate example sets the specified device certificate to INACTIVE status.

```
aws iot update-certificate \
    --certificate-id {{d1eb269fb55a628552143c8f96eb3c258fcd5331ea113e766ba0c82bf225f0be}} \
    --new-status {{INACTIVE}}
```
This command produces no output.
For more information, see [Activate or deactivate a client certificate](https://docs.aws.amazon.com/iot/latest/developerguide/activate-or-deactivate-device-cert.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [UpdateCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-certificate.html) in *AWS CLI Command Reference*.

## update-custom-metric

<a name="iot_UpdateCustomMetric_cli_topic"></a>

The following code example shows how to use update-custom-metric.

AWS CLI
To update a custom metric
The following update-custom-metric example updates a custom metric to have a new display-name.

```
aws iot update-custom-metric \
    --metric-name {{batteryPercentage}} \
    --display-name '{{remaining battery percentage on device}}'
```
Output:

```
{
    "metricName": "batteryPercentage",
    "metricArn": "arn:aws:iot:us-west-2:1234564789012:custommetric/batteryPercentage",
    "metricType": "number",
    "displayName": "remaining battery percentage on device",
    "creationDate": "2020-11-17T23:01:35.110000-08:00",
    "lastModifiedDate": "2020-11-17T23:02:12.879000-08:00"
}
```
For more information, see [Custom metrics](https://docs.aws.amazon.com/iot/latest/developerguide/dd-detect-custom-metrics.html) in the *AWS IoT Core Developer Guide*.
+  For API details, see [UpdateCustomMetric](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/update-custom-metric.html) in *AWS CLI Command Reference*.
