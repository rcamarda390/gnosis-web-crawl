---
title: "controltower: Description (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/index.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-10-08"
task: "Use controltower: Description (cont. 2)."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-3.md
---

# controltower

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/index.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-10-08 · Last reviewed: 2026-11-25 · Task: Use controltower: Description (cont. 2).

## Description (cont. 2)

For more information about these types of resources, see the  Amazon Web Services Control Tower User Guide [https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower).html__ .

About control APIs

These interfaces allow you to apply the Amazon Web Services library of pre-defined controls to your organizational units, programmatically. In Amazon Web Services Control Tower, the terms “control” and “guardrail” are synonyms.

To call these APIs, you’ll need to know:
- the controlIdentifier for the control–or guardrail–you are targeting.
- the ARN associated with the target organizational unit (OU), which we call the targetIdentifier .
- the ARN associated with a resource that you wish to tag or untag.

To get the controlIdentifier for your Amazon Web Services Control Tower control:

The controlIdentifier is an ARN that is specified for each control. You can view the controlIdentifier in the console on the Control details page, as well as in the documentation.

About identifiers for Amazon Web Services Control Tower

The Amazon Web Services Control Tower controlIdentifier is unique in each Amazon Web Services Region for each control. You can find the controlIdentifier for each Region and control in the [Tables of control metadata](https://docs.aws.amazon.com/controltower/latest/controlreference/control-metadata-tables.html) or the [Control availability by Region tables](https://docs.aws.amazon.com/controltower/latest/controlreference/control-region-tables.html) in the Amazon Web Services Control Tower Controls Reference Guide .

## Description (cont. 3)

A quick-reference list of control identifers for the Amazon Web Services Control Tower legacy Strongly recommended and Elective controls is given in [Resource identifiers for APIs and controls](https://docs.aws.amazon.com/controltower/latest/controlreference/control-identifiers.html.html) in the  Amazon Web Services Control Tower Controls Reference Guide [https://docs.aws.amazon.com/controltower/latest/controlreference/control-identifiers](https://docs.aws.amazon.com/controltower/latest/controlreference/control-identifiers).html__ . Remember that Mandatory controls cannot be added or removed.

## Note

Some controls have two identifiers
- ARN format for Amazon Web Services Control Tower: arn:aws:controltower:{REGION}::control/{CONTROL_TOWER_OPAQUE_ID} Example: arn:aws:controltower:us-west-2::control/AWS-GR_AUTOSCALING_LAUNCH_CONFIG_PUBLIC_IP_DISABLED
- ARN format for Amazon Web Services Control Catalog: arn:{PARTITION}:controlcatalog:::control/{CONTROL_CATALOG_OPAQUE_ID}

You can find the {CONTROL_CATALOG_OPAQUE_ID} in the  Amazon Web Services Control Tower Controls Reference Guide [https://docs.aws.amazon.com/controltower/latest/controlreference/all-global-identifiers](https://docs.aws.amazon.com/controltower/latest/controlreference/all-global-identifiers).html__ , or in the Amazon Web Services Control Tower console, on the Control details page.

The Amazon Web Services Control Tower APIs for enabled controls, such as GetEnabledControl and ListEnabledControls always return an ARN of the same type given when the control was enabled.

To get the targetIdentifier :

The targetIdentifier is the ARN for an OU.

In the Amazon Web Services Organizations console, you can find the ARN for the OU on the Organizational unit details page associated with that OU.
