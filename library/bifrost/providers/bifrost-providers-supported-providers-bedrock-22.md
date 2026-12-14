---
title: "AWS Bedrock: Example: application inference profile alongside a cross-region profile (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Example: application inference profile alongside a cross-region profile (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-21.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-23.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Example: application inference profile alongside a cross-region profile (cont. 1).

## Example: application inference profile alongside a cross-region profile (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "bedrock": {
>       "keys": [
>         {
>           "name": "bedrock-mixed",
>           "models": ["*"],
>           "weight": 1.0,
>           "aliases": {
>             "claude-opus-4-8-alias": {
>               "model_id": "abc12xyz",
>               "model_name": "claude-opus-4-8",
>               "model_family": "anthropic",
>               "inference_profile_arn": "arn:aws:bedrock:us-east-1:123456789012:application-inference-profile"
>             },
>             "claude-sonnet-4-5": "us.anthropic.claude-sonnet-4-5-20250929-v1:0"
>           },
>           "bedrock_key_config": {
>             "access_key": "env.AWS_ACCESS_KEY_ID",
>             "secret_key": "env.AWS_SECRET_ACCESS_KEY",
>             "region": "us-east-1"
>           }
>         }
>       ]
>     }
>   }
> }
> ```
>
> When every model on the key is an application inference profile, drop the per-alias override and set the ARN once:
>
> ```json theme={null}
> {
>   "aliases": {
>     "claude-opus-4-8": "abc12xyz",
>     "claude-sonnet-4-5": "jkl78mno"
>   },
>   "bedrock_key_config": {
>     "access_key": "env.AWS_ACCESS_KEY_ID",
>     "secret_key": "env.AWS_SECRET_ACCESS_KEY",
>     "region": "us-east-1",
>     "arn": "arn:aws:bedrock:us-east-1:123456789012:application-inference-profile"
>   }
> }
> ```

## Example: application inference profile alongside a cross-region profile (cont. 2)

> [tab] API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/providers/bedrock/keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "bedrock-mixed",
>     "models": ["*"],
>     "weight": 1.0,
>     "aliases": {
>       "claude-opus-4-8-alias": {
>         "model_id": "abc12xyz",
>         "model_name": "claude-opus-4-8",
>         "model_family": "anthropic",
>         "inference_profile_arn": "arn:aws:bedrock:us-east-1:123456789012:application-inference-profile"
>       },
>       "claude-sonnet-4-5": "us.anthropic.claude-sonnet-4-5-20250929-v1:0"
>     },
>     "bedrock_key_config": {
>       "access_key": "env.AWS_ACCESS_KEY_ID",
>       "secret_key": "env.AWS_SECRET_ACCESS_KEY",
>       "region": "us-east-1"
>     }
>   }'
> ```

> [!NOTE]
>
> These examples use "models": ["*"]. With a restricted list, the entries must
> be the alias names (claude-opus-4-8-alias), not the profile resource IDs
>
> * key selection matches the requested model name before aliases are resolved.
>   The same applies to blacklisted_models. See [Aliasing
>   Models](https://docs.getbifrost.ai/providers/aliasing-models.md).

Verify the deployment resolves end to end:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "bedrock/claude-opus-4-8-alias",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

## Endpoints

* Runtime API: bedrock-runtime.{region}.amazonaws.com/model/{path}
* Control Plane: bedrock.{region}.amazonaws.com (list models)
* Batch API: Via bedrock-runtime

## 13. Error Handling

HTTP Status Mapping:

| Status | Bifrost Error Type | Notes |
| - | - | - |
| 400 | invalid_request_error | Bad request parameters |
| 401 | authentication_error | Invalid/expired credentials |
| 403 | permission_denied_error | Access denied to model/resource |
| 404 | not_found_error | Model or resource not found |
| 429 | rate_limit_error | Rate limit exceeded |
| 500 | api_error | Server error |
| 529 | overloaded_error | Service overloaded |

Error Response Structure:

```go theme={null}
type BifrostError struct {
    IsBifrostError bool
    StatusCode     *int
    Error: {
        Type:    string    // Error classification
        Message: string    // Human-readable message
        Error:   error     // Underlying error
    }
}
```

Special Cases:

* Context cancellation → RequestCancelled
* Request timeout → ErrProviderRequestTimedOut
* Streaming errors → Sent via channel with stream end indicator
* Response unmarshalling → ErrProviderResponseUnmarshal
