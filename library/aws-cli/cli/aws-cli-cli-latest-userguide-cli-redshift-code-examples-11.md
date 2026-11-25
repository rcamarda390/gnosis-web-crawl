---
title: "Amazon Redshift examples using AWS CLI: delete-event-subscription"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Redshift examples using AWS CLI: delete-event-subscription."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-redshift-code-examples-12.md
---

# Amazon Redshift examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_redshift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Redshift examples using AWS CLI: delete-event-subscription.

## delete-event-subscription

<a name="redshift_DeleteEventSubscription_cli_topic"></a>

The following code example shows how to use delete-event-subscription.

AWS CLI
To delete event subscription
The following delete-event-subscription example deletes the specified event notification subscription.

```
aws redshift delete-event-subscription \
    --subscription-name {{mysubscription}}
```
This command produces no output.
For more information, see [Subscribing to Amazon Redshift Event Notifications](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-event-notifications.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [DeleteEventSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/delete-event-subscription.html) in *AWS CLI Command Reference*.

## delete-hsm-client-certificate

<a name="redshift_DeleteHsmClientCertificate_cli_topic"></a>

The following code example shows how to use delete-hsm-client-certificate.

AWS CLI
To delete HSM client certificate
The following delete-hsm-client-certificate example deletes an HSM client certificate.

```
aws redshift delete-hsm-client-certificate \
    --hsm-client-certificate-identifier {{myhsmclientcert}}
```
This command produces no output.
For more information, see [Amazon Redshift API Permissions Reference](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-policy-resources.resource-permissions.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [DeleteHsmClientCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/delete-hsm-client-certificate.html) in *AWS CLI Command Reference*.

## delete-hsm-configuration

<a name="redshift_DeleteHsmConfiguration_cli_topic"></a>

The following code example shows how to use delete-hsm-configuration.

AWS CLI
To delete an HSM configuration
The following delete-hsm-configuration example deletes the specified HSM configuration from the current AWS account.

```
aws redshift delete-hsm-configuration \
    --hsm-configuration-identifier {{myhsmconnection}}
```
This command produces no output.
For more information, see [Amazon Redshift database encryption](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-db-encryption.html) in the *Amazon Redshift Management Guide*.
+  For API details, see [DeleteHsmConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/delete-hsm-configuration.html) in *AWS CLI Command Reference*.

## delete-scheduled-action

<a name="redshift_DeleteScheduledAction_cli_topic"></a>

The following code example shows how to use delete-scheduled-action.

AWS CLI
To delete scheduled action
The following delete-scheduled-action example deletes the specified scheduled action.

```
aws redshift delete-scheduled-action \
    --scheduled-action-name {{myscheduledaction}}
```
This command produces no output.
For more information, see [Scheduling a resize](https://docs.aws.amazon.com/redshift/latest/mgmt/resizing-cluster.html#rs-restore-resize-overview-schedule) in the *Amazon Redshift Management Guide*.
+  For API details, see [DeleteScheduledAction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/delete-scheduled-action.html) in *AWS CLI Command Reference*.

## delete-snapshot-copy-grant

<a name="redshift_DeleteSnapshotCopyGrant_cli_topic"></a>

The following code example shows how to use delete-snapshot-copy-grant.

AWS CLI
To delete snapshot copy grant
The following delete-snapshot-copy-grant example deletes the specified snapshot copy grant.

```
aws redshift delete-snapshot-copy-grant \
    --snapshot-copy-grant-name {{mysnapshotcopygrantname}}
```
This command produces no output.
For more information, see [Amazon Redshift Database Encryption](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-db-encryption.html) in the *Amazon Redshift Cluster Management Guide*.
+  For API details, see [DeleteSnapshotCopyGrant](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/redshift/delete-snapshot-copy-grant.html) in *AWS CLI Command Reference*.
