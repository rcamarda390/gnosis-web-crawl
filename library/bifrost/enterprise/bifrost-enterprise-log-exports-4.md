---
title: "Log Exports: Payload format: JSON or Parquet (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Log Exports: Payload format: JSON or Parquet (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-5.md
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Log Exports: Payload format: JSON or Parquet (cont. 1).

## Payload format: JSON or Parquet (cont. 1)

Switching formats, in either direction, does not rewrite existing objects. Bifrost keeps serving logs written before the switch: when the object in the configured format is missing, it reads the object in the other format at the same path (.json.gz or .parquet), and deleting a log removes both. A log updated after the switch (for example, a streamed response finishing) is rewritten in the configured format, and the copy in the old format is deleted, so each log keeps a single object.

To query request-log payloads from Athena in a bucket that has only ever been written with format: parquet:

```sql theme={null}
CREATE EXTERNAL TABLE bifrost_log_payloads (
  `timestamp`    string,
  provider       string,
  model          string,
  status         string,
  input_history  string,
  output_message string,
  params         string,
  token_usage    string,
  raw_request    string,
  raw_response   string
)
STORED AS PARQUET
LOCATION 's3://<bucket>/<prefix>/logs/';
```

Columns that a given log does not have are read as NULL. The log ID is the object's file name, available in Athena as regexp_extract("$path", '([^/]+)\.parquet$', 1), for joining back to the logs database.

> [!WARNING]
>
> Athena reads every file under a table's LOCATION and does not filter by file extension. In a bucket that switched from json to parquet, the hour folders written before the switch hold .json.gz objects, and a log from before the switch that is updated afterwards is rewritten as .parquet in its original hour folder. So pre-switch folders can hold both formats, and pointing the table above at logs/ fails on the JSON files.

For a bucket that switched formats, use partition projection over the hour folders and start the range at the first full hour after the switch, so Athena never lists a folder that can hold JSON:

## Payload format: JSON or Parquet (cont. 2)

```sql theme={null}
CREATE EXTERNAL TABLE bifrost_log_payloads (
  `timestamp`    string,
  provider       string,
  model          string,
  status         string,
  input_history  string,
  output_message string,
  token_usage    string
)
PARTITIONED BY (hour string)
STORED AS PARQUET
LOCATION 's3://<bucket>/<prefix>/logs/'
TBLPROPERTIES (
  'projection.enabled'          = 'true',
  'projection.hour.type'        = 'date',
  'projection.hour.format'      = 'yyyy/MM/dd/HH',
  'projection.hour.range'       = '<first full hour after the switch, e.g. 2026/10/14/00>,NOW',
  'projection.hour.interval'    = '1',
  'projection.hour.interval.unit' = 'HOURS',
  'storage.location.template'   = 's3://<bucket>/<prefix>/logs/${hour}/'
);
```

Payloads from before the switch stay readable through Bifrost but are left out of this table. Engines that can filter by file name do not need the cutoff. For example, DuckDB can read `read_parquet('s3://<bucket>/<prefix>/logs/**/*.parquet')`, and Spark can use spark.read.option("pathGlobFilter", "*.parquet").option("recursiveFileLookup", "true").parquet("s3://<bucket>/<prefix>/logs/").
