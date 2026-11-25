---
title: "Amazon RDS Performance Insights examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS Performance Insights examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-pi-code-examples-6.md
---

# Amazon RDS Performance Insights examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_pi_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS Performance Insights examples using AWS CLI: tag-resource.

## tag-resource

<a name="pi_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add a tag to a performance analysis report
The following tag-resource example adds the tag key name with the tag value test-tag to a performance analysis report with the report ID report-0d99cc91c4422ee61.

```
aws pi tag-resource \
    --service-type {{RDS}} \
    --resource-arn {{arn:aws:pi:us-west-2:123456789012:perf-reports/RDS/db-abcdefg123456789/report-0d99cc91c4422ee61}} \
    --tags {{Key=name,Value=test-tag}}
```
This command produces no output.
For more information about tagging performance analysis reports, see [AWS CLI examples for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.API.Examples.html) in the *Amazon RDS User Guide* and [AWS CLI examples for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.API.Examples.html) in the *Amazon Aurora User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="pi_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To delete a tag for a performance analysis report
The following untag-resource example deletes the tag name for a performance analysis report with the report ID report-0d99cc91c4422ee61.

```
aws pi untag-resource \
    --service-type {{RDS}} \
    --resource-arn {{arn:aws:pi:us-west-2:123456789012:perf-reports/RDS/db-abcdefg123456789/report-0d99cc91c4422ee61}} \
    --tag-keys {{name}}
```
This command produces no output.
For more information about tagging performance analysis reports, see [AWS CLI examples for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.API.Examples.html) in the *Amazon RDS User Guide* and [AWS CLI examples for Performance Insights](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.API.Examples.html) in the *Amazon Aurora User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/pi/untag-resource.html) in *AWS CLI Command Reference*.
