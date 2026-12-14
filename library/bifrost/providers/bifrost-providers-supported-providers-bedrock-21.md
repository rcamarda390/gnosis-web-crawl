---
title: "AWS Bedrock: The ARN must not include the resource ID"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: The ARN must not include the resource ID."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-20.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-22.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: The ARN must not include the resource ID.

## The ARN must not include the resource ID

The ARN field is a prefix; Bifrost appends the model ID from aliases to it.

| | Value |
| - | - |
| ✅ Correct | arn:aws:bedrock:us-east-1:123456789012:application-inference-profile |
| ❌ Wrong | arn:aws:bedrock:us-east-1:123456789012:application-inference-profile/abc12xyz |

> [!WARNING]
>
> Keeping the trailing /{resource-id} doubles it in the path
> (.../application-inference-profile/abc12xyz/abc12xyz/converse) and the
> request fails. The mirror mistake fails the same way: put the resource ID in
> aliases, never the full ARN.

The ARN's region must match the region Bifrost signs with - the deployment-level Region when set, otherwise the key-level Region.

## IAM permissions for application inference profiles

The profile is a resource in its own right, so a policy that grants only foundation-model access produces:

```
403 User: arn:aws:iam::123456789012:user/my-bedrock-user is not authorized to perform:
bedrock:InvokeModelWithResponseStream on resource:
arn:aws:bedrock:us-east-1:123456789012:application-inference-profile/abc12xyz
because no identity-based policy allows the bedrock:InvokeModelWithResponseStream action
```

Grant the profile to the IAM user or role Bifrost signs with:

```json theme={null}
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "InvokeApplicationInferenceProfile",
      "Effect": "Allow",
      "Action": ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"],
      "Resource": "arn:aws:bedrock:us-east-1:123456789012:application-inference-profile/*"
    }
  ]
}
```

* bedrock:InvokeModelWithResponseStream is a separate action from bedrock:InvokeModel - streaming requests fail without it even when non-streaming requests succeed.
* The role also needs bedrock:InvokeModel* on the underlying foundation model in every region the profile is associated with. Roles that already invoke Bedrock models have this; a fresh role does not.
* The 403 names the exact action and resource it wanted. Grant that pair.

## Example: application inference profile alongside a cross-region profile

An application inference profile for Claude Opus 4.8 (resource ID abc12xyz, us-east-1) served as claude-opus-4-8-alias, on the same key as a plain cross-region profile.

> [tab] Web UI
>
> AWS Bedrock Edit key dialog in the Bifrost Web UI with a deployment row expanded, showing Canonical model name, Model family, and the Bedrock overrides Region and Inference profile ARN fields
>
> 1. Navigate to "Model Providers" → "Configurations" → "AWS Bedrock" and edit your key
> 2. Add a deployment row - Deployment name: claude-opus-4-8-alias, Model ID: abc12xyz
> 3. Expand the row and set:
>    * Canonical model name: claude-opus-4-8 - a profile resource ID carries no pricing information, so cost logs stay empty without this
>    * Model family: anthropic - a profile resource ID is not parseable into a family either
>    * Inference profile ARN: arn:aws:bedrock:us-east-1:123456789012:application-inference-profile
>    * Region: only when this deployment lives in a different region than the key
> 4. Save, then call the model as bedrock/claude-opus-4-8-alias
