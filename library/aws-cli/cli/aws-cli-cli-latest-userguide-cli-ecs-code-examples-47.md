---
title: "Amazon ECS examples using AWS CLI: update-service (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon ECS examples using AWS CLI: update-service (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-46.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ecs-code-examples-48.md
---

# Amazon ECS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ecs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon ECS examples using AWS CLI: update-service (cont. 2).

## update-service (cont. 2)

For more information, see [Update an Amazon ECS service using the console](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/update-service-console-v2.html) in the *Amazon ECS Developer Guide*.
Example 2: To change the number of tasks in a service
The following update-service example updates the desired task count of the service my-http-service from to 2.

```
aws ecs update-service \
    --cluster {{MyCluster}} \
    --service {{my-http-service}} \
    --desired-count {{2}}
```
Output:
