---
title: "Amazon RDS examples using AWS CLI: download-db-log-file-portion"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: download-db-log-file-portion."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-69.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-71.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: download-db-log-file-portion.

## download-db-log-file-portion

<a name="rds_DownloadDbLogFilePortion_cli_topic"></a>

The following code example shows how to use download-db-log-file-portion.

AWS CLI
Example 1: To download the latest part of a DB log file
The following download-db-log-file-portion example downloads only the latest part of your log file, saving it to a local file named tail.txt.

```
aws rds download-db-log-file-portion \
    --db-instance-identifier {{test-instance}} \
    --log-file-name {{log.txt}} \
    --output {{text}} {{>}} {{tail.txt}}
```
This command produces no output.
The saved file might contain blank lines. They appear at the end of each part of the log file while being downloaded.
For more information, see [Downloading a database log file](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.Procedural.Downloading.html) in the *Amazon RDS User Guide*.
Example 2: To download an entire DB log file
The following download-db-log-file-portion example downloads the entire log file, using the --starting-token 0 parameter, and saves the output to a local file named full.txt.

```
aws rds download-db-log-file-portion \
    --db-instance-identifier {{test-instance}} \
    --log-file-name {{log.txt}} \
    --starting-token {{0}} \
    --output {{text}} {{>}} {{full.txt}}
```
This command produces no output.
The saved file might contain blank lines. They appear at the end of each part of the log file while being downloaded.
For more information, see [Downloading a database log file](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.Procedural.Downloading.html) in the *Amazon RDS User Guide*.
+  For API details, see [DownloadDbLogFilePortion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/download-db-log-file-portion.html) in *AWS CLI Command Reference*.

## enable-http-endpoint

<a name="rds_EnableHttpEndpoint_cli_topic"></a>

The following code example shows how to use enable-http-endpoint.

AWS CLI
To enable the RDS Data API for a DB cluster
The following enable-http-endpoint example enables the RDS Data API for the specified Aurora DB cluster.

```
aws rds enable-http-endpoint \
    --resource-arn {{arn:aws:rds:us-west-2:123456789012:cluster:test-aurora-pg-cluster}}
```
Output:

```
{
    "ResourceArn": "arn:aws:rds:us-west-2:123456789012:cluster:test-aurora-pg-cluster",
    "HttpEndpointEnabled": true
}
```
For more information, see [Enabling the Amazon RDS Data API](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.enabling.html) in the *Amazon Aurora User Guide*.
+  For API details, see [EnableHttpEndpoint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/enable-http-endpoint.html) in *AWS CLI Command Reference*.
