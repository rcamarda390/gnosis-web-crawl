---
title: "Secrets Manager examples using AWS CLI: replicate-secret-to-regions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_secrets-manager_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Secrets Manager examples using AWS CLI: replicate-secret-to-regions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-secrets-manager-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-secrets-manager-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-secrets-manager-code-examples-10.md
---

# Secrets Manager examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_secrets-manager_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secrets Manager examples using AWS CLI: replicate-secret-to-regions.

## replicate-secret-to-regions

<a name="secrets-manager_ReplicateSecretToRegions_cli_topic"></a>

The following code example shows how to use replicate-secret-to-regions.

AWS CLI
To replicate a secret to another region
The following replicate-secret-to-regions example replicates a secret to eu-west-3. The replica is encrypted with the AWS managed key aws/secretsmanager.

```
aws secretsmanager replicate-secret-to-regions \
    --secret-id {{MyTestSecret}} \
    --add-replica-regions {{Region=eu-west-3}}
```
Output:

```
{
    "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestSecret-1a2b3c",
    "ReplicationStatus": [
        {
            "Region": "eu-west-3",
            "KmsKeyId": "alias/aws/secretsmanager",
            "Status": "InProgress"
        }
    ]
}
```
For more information, see [Replicate a secret to another Region](https://docs.aws.amazon.com/secretsmanager/latest/userguide/replicate-existing-secret.html) in the *Secrets Manager User Guide*.
+  For API details, see [ReplicateSecretToRegions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/secretsmanager/replicate-secret-to-regions.html) in *AWS CLI Command Reference*.

## restore-secret

<a name="secrets-manager_RestoreSecret_cli_topic"></a>

The following code example shows how to use restore-secret.

AWS CLI
To restore a previously deleted secret
The following restore-secret example restores a secret that was previously scheduled for deletion.

```
aws secretsmanager restore-secret \
    --secret-id {{MyTestSecret}}
```
Output:

```
{
    "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestSecret-a1b2c3",
    "Name": "MyTestSecret"
}
```
For more information, see [Delete a secret](https://docs.aws.amazon.com/secretsmanager/latest/userguide/manage_delete-secret.html) in the *Secrets Manager User Guide*.
+  For API details, see [RestoreSecret](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/secretsmanager/restore-secret.html) in *AWS CLI Command Reference*.

## rotate-secret

<a name="secrets-manager_RotateSecret_cli_topic"></a>

The following code example shows how to use rotate-secret.

AWS CLI
Example 1: To configure and start automatic rotation for a secret
The following rotate-secret example configures and starts automatic rotation for a secret. Secrets Manager rotates the secret once immediately, and then every eight hours in a two hour window. The output shows the VersionId of the new secret version created by rotation.

```
aws secretsmanager rotate-secret \
    --secret-id {{MyTestDatabaseSecret}} \
    --rotation-lambda-arn {{arn:aws:lambda:us-west-2:1234566789012:function:SecretsManagerTestRotationLambda}} \
    --rotation-rules "{\"ScheduleExpression\": \"cron(0 8/8 * * ? *)\", \"Duration\": \"2h\"}"
```
Output:

```
{
    "ARN": "aws:arn:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
    "Name": "MyTestDatabaseSecret",
    "VersionId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Rotate secrets](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html) in the *Secrets Manager User Guide*.
Example 2: To configure and start automatic rotation on a rotation interval
The following rotate-secret example configures and starts automatic rotation for a secret. Secrets Manager rotates the secret once immediately, and then every 10 days. The output shows the VersionId of the new secret version created by rotation.

```
aws secretsmanager rotate-secret \
    --secret-id {{MyTestDatabaseSecret}} \
    --rotation-lambda-arn {{arn:aws:lambda:us-west-2:1234566789012:function:SecretsManagerTestRotationLambda}} \
    --rotation-rules "{\"ScheduleExpression\": \"rate(10 days)\"}"
```
Output:
