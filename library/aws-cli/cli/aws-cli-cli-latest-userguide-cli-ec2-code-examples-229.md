---
title: "Amazon EC2 examples using AWS CLI: enable-ipam-organization-admin-account"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: enable-ipam-organization-admin-account."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-228.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-230.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: enable-ipam-organization-admin-account.

## enable-ipam-organization-admin-account

<a name="ec2_EnableIpamOrganizationAdminAccount_cli_topic"></a>

The following code example shows how to use enable-ipam-organization-admin-account.

AWS CLI
To integrate with AWS Organizations and delegate a member account as the IPAM account
The following enable-ipam-organization-admin-account example integrates IPAM with AWS Organizations and delegates a member account as the IPAM account.

```
aws ec2 enable-ipam-organization-admin-account \
    --delegated-admin-account-id {{123456789012}}
```
Output:

```
{
    "Success": true
}
```
For more information, see [Integrate IPAM with AWS Organizations](https://docs.aws.amazon.com/vpc/latest/ipam/enable-integ-ipam.html) in the *Amazon VPC IPAM User Guide*.
+  For API details, see [EnableIpamOrganizationAdminAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-ipam-organization-admin-account.html) in *AWS CLI Command Reference*.

## enable-reachability-analyzer-organization-sharing

<a name="ec2_EnableReachabilityAnalyzerOrganizationSharing_cli_topic"></a>

The following code example shows how to use enable-reachability-analyzer-organization-sharing.

AWS CLI
To enable trusted access for Reachability Analyzer
The following enable-reachability-analyzer-organization-sharing example enables trusted access for Reachability Analyzer.

```
aws ec2 enable-reachability-analyzer-organization-sharing
```
This command produces no output.
For more information, see [Cross-account analyses](https://docs.aws.amazon.com/vpc/latest/reachability/multi-account.html) in the *Reachability Analyzer User Guide*.
+  For API details, see [EnableReachabilityAnalyzerOrganizationSharing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-reachability-analyzer-organization-sharing.html) in *AWS CLI Command Reference*.

## enable-serial-console-access

<a name="ec2_EnableSerialConsoleAccess_cli_topic"></a>

The following code example shows how to use enable-serial-console-access.

AWS CLI
To enable access to the serial console for your account
The following enable-serial-console-access example enables account access to the serial console.

```
aws ec2 enable-serial-console-access
```
Output:

```
{
    "SerialConsoleAccessEnabled": true
}
```
For more information, see [EC2 Serial Console](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-serial-console.html) in the *Amazon EC2 User Guide*.
+  For API details, see [EnableSerialConsoleAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-serial-console-access.html) in *AWS CLI Command Reference*.

## enable-snapshot-block-public-access

<a name="ec2_EnableSnapshotBlockPublicAccess_cli_topic"></a>

The following code example shows how to use enable-snapshot-block-public-access.

AWS CLI
To enable block public access for snapshots
The following enable-snapshot-block-public-access example blocks all public sharing of your snapshots.

```
aws ec2 enable-snapshot-block-public-access \
    --state {{block-all-sharing}}
```
Output:

```
{
    "State": "block-all-sharing"
}
```
For more information, see [Block public access for snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/block-public-access-snapshots.html) in the *Amazon EBS User Guide*.
+  For API details, see [EnableSnapshotBlockPublicAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/enable-snapshot-block-public-access.html) in *AWS CLI Command Reference*.
