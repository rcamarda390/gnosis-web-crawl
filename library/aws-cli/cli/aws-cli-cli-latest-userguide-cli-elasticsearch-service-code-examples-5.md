---
title: "OpenSearch Service examples using AWS CLI: describe-elasticsearch-domains"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticsearch-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use OpenSearch Service examples using AWS CLI: describe-elasticsearch-domains."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticsearch-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticsearch-service-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticsearch-service-code-examples-6.md
---

# OpenSearch Service examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticsearch-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenSearch Service examples using AWS CLI: describe-elasticsearch-domains.

## describe-elasticsearch-domains

<a name="elasticsearch-service_DescribeElasticsearchDomains_cli_topic"></a>

The following code example shows how to use describe-elasticsearch-domains.

AWS CLI
To get details for one or more domains
The following describe-elasticsearch-domains example provides configuration details for one or more domains.

```
aws es describe-elasticsearch-domains \
    --domain-names {{cli-example-1}} {{cli-example-2}}
```
Output:
