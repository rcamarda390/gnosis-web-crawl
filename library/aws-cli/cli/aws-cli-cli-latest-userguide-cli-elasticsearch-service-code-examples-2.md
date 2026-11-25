---
title: "OpenSearch Service examples using AWS CLI: describe-elasticsearch-domain-config"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticsearch-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use OpenSearch Service examples using AWS CLI: describe-elasticsearch-domain-config."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticsearch-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticsearch-service-code-examples-3.md
---

# OpenSearch Service examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticsearch-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenSearch Service examples using AWS CLI: describe-elasticsearch-domain-config.

## describe-elasticsearch-domain-config

<a name="elasticsearch-service_DescribeElasticsearchDomainConfig_cli_topic"></a>

The following code example shows how to use describe-elasticsearch-domain-config.

AWS CLI
To get domain configuration details
The following describe-elasticsearch-domain-config example provides configuration details for a given domain, along with status information for each individual domain component.

```
aws es describe-elasticsearch-domain-config \
    --domain-name {{cli-example}}
```
Output:
