---
title: "DataSync examples using AWS CLI: update-location-nfs"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_datasync_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use DataSync examples using AWS CLI: update-location-nfs."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-datasync-code-examples.md
---

# DataSync examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_datasync_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DataSync examples using AWS CLI: update-location-nfs.

## update-location-nfs

<a name="datasync_UpdateLocationNfs_cli_topic"></a>

The following code example shows how to use update-location-nfs.

AWS CLI
To update your transfer location with a new agent
The following update-location-nfs example updates your DataSync NFS location with a new agent.

```
aws datasync update-location-nfs \
    --location-arn {{arn:aws:datasync:us-west-2:123456789012:location/loc-abcdef01234567890}} \
    --on-prem-config {{AgentArns=arn:aws:datasync:us-west-2:123456789012:agent/agent-1234567890abcdef0}}
```
This command produces no output.
For more information, see [Replacing your agent](https://docs.aws.amazon.com/datasync/latest/userguide/replacing-agent.html) in the *AWS DataSync User Guide*.
+  For API details, see [UpdateLocationNfs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/datasync/update-location-nfs.html) in *AWS CLI Command Reference*.

## update-location-object-storage

<a name="datasync_UpdateLocationObjectStorage_cli_topic"></a>

The following code example shows how to use update-location-object-storage.

AWS CLI
To update your transfer location with a new agent
The following update-location-object-storage example updates your DataSync object storage location with a new agent.

```
aws datasync update-location-object-storage \
    --location-arn {{arn:aws:datasync:us-west-2:123456789012:location/loc-abcdef01234567890}} \
    --agent-arns {{arn:aws:datasync:us-west-2:123456789012:agent/agent-1234567890abcdef0}} \
    --secret-key {{secret-key-for-object-storage}}
```
This command produces no output.
For more information, see [Replacing your agent](https://docs.aws.amazon.com/datasync/latest/userguide/replacing-agent.html) in the *AWS DataSync User Guide*.
+  For API details, see [UpdateLocationObjectStorage](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/datasync/update-location-object-storage.html) in *AWS CLI Command Reference*.

## update-location-smb

<a name="datasync_UpdateLocationSmb_cli_topic"></a>

The following code example shows how to use update-location-smb.

AWS CLI
To update your transfer location with a new agent
The following update-location-smb example updates your DataSync SMB location with a new agent.

```
aws datasync update-location-smb \
    --location-arn {{arn:aws:datasync:us-west-2:123456789012:location/loc-abcdef01234567890}} \
    --agent-arns {{arn:aws:datasync:us-west-2:123456789012:agent/agent-1234567890abcdef0}} \
    --password {{smb-file-server-password}}
```
This command produces no output.
For more information, see [Replacing your agent](https://docs.aws.amazon.com/datasync/latest/userguide/replacing-agent.html) in the *AWS DataSync User Guide*.
+  For API details, see [UpdateLocationSmb](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/datasync/update-location-smb.html) in *AWS CLI Command Reference*.
