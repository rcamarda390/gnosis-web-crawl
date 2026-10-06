---
title: "AWS Bedrock: Where to put the ARN: key level vs deployment level"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: Where to put the ARN: key level vs deployment level."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-19", "bifrost-providers-supported-providers-bedrock-21"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: Where to put the ARN: key level vs deployment level.

## Where to put the ARN: key level vs deployment level

| Level | Field | Applies to |
| - | - | - |
| Key | `bedrock_key_config.arn` (Web UI: **ARN (Optional)** on the key form) | Every model served by that key |
| Deployment / alias | `inference_profile_arn` (Web UI: expand a deployment row → **Bedrock overrides** → **Inference profile ARN**) | That deployment only; overrides the key-level ARN |

Resolution order is **deployment ARN → key ARN → none**. A blank deployment ARN falls through to the key-level value.

Pick the level by what the key holds:

* **Every model on the key is an application inference profile** - set `arn` once at the key level and list only resource IDs in `aliases`. No per-deployment configuration needed.
* **The key mixes profile types** - some foundation models or cross-region profiles alongside application inference profiles - leave the key-level `arn` blank and set **Inference profile ARN** on only the deployments that need it. The rest keep sending the bare model ID.

## The ARN must not include the resource ID

The ARN field is a prefix; Bifrost appends the model ID from `aliases` to it.

| | Value |
| - | - |
| ✅ Correct | `arn:aws:bedrock:us-east-1:123456789012:application-inference-profile` |
| ❌ Wrong | `arn:aws:bedrock:us-east-1:123456789012:application-inference-profile/abc12xyz` |

<Warning>
  Keeping the trailing `/{resource-id}` doubles it in the path
  (`.../application-inference-profile/abc12xyz/abc12xyz/converse`) and the
  request fails. The mirror mistake fails the same way: put the resource ID in
  `aliases`, never the full ARN.
</Warning>

The ARN's region must match the region Bifrost signs with - the deployment-level **Region** when set, otherwise the key-level **Region**.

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

* `bedrock:InvokeModelWithResponseStream` is a separate action from `bedrock:InvokeModel` - streaming requests fail without it even when non-streaming requests succeed.
* The role also needs `bedrock:InvokeModel*` on the underlying foundation model in every region the profile is associated with. Roles that already invoke Bedrock models have this; a fresh role does not.
* The 403 names the exact action and resource it wanted. Grant that pair.
