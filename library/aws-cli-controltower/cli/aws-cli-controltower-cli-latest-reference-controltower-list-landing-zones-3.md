---
title: "list-landing-zones: Output"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-landing-zones.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use list-landing-zones: Output."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-landing-zones.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-landing-zones-2.md
---

# list-landing-zones

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-landing-zones.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use list-landing-zones: Output.

## Output

landingZones -> (list)

The ARN of the landing zone.

Constraints:
- min: 0
- max: 1

(structure)

Returns a summary of information about a landing zone.

arn -> (string)

The ARN of the landing zone.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

nextToken -> (string)

Retrieves the next page of results. If the string is empty, the response is the end of the results.
