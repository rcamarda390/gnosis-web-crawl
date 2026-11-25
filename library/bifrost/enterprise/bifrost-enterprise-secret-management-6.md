---
title: "Secret Management: Fragment references"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/secret-management.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secret Management: Fragment references."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management-5.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-secret-management-7.md
---

# Secret Management

> Source: https://docs.getbifrost.ai/enterprise/secret-management.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secret Management: Fragment references.

## Fragment references

If your secret manager holds a JSON object with multiple keys, use vault.<path>#<key> to extract a single field.

For example, if prod/shared-keys contains:

```json theme={null}
{
  "openai_api_key": "sk-...",
  "anthropic_api_key": "sk-ant-..."
}
```

You can reference each key independently:

```
vault.prod/shared-keys#openai_api_key
vault.prod/shared-keys#anthropic_api_key
```

Both resolve to their respective values with a single backend fetch for the shared secret.

> [!NOTE]
>
> Fragment references are never auto-deleted by Bifrost in read_and_write mode, because the secret is externally managed and may be shared with other services.

## Azure Key Vault secret names

Key Vault secret names only allow letters, digits, and -, and are case-insensitive. Bifrost maps a reference path to a secret name like this:

* A path that is already a valid name is used as-is. vault.openai-api-key reads the secret named openai-api-key. Use this form to reference secrets you created yourself.
* Any other path is encoded. / becomes -s, _ becomes -u, . becomes -d, - becomes -h, and an uppercase letter becomes -c followed by the lowercase letter. For example, vault.bifrost/providers/openai/key reads the secret bifrost-sproviders-sopenai-skey.

Secrets that Bifrost writes in read_and_write mode always use the encoded form, because their paths look like <prefix>/<table>/<id>/.... Encoded names never collide with each other. A secret you create yourself can only clash with one if you give it an encoded-looking name such as bifrost-s..., so avoid that pattern. An encoded name longer than 127 characters is rejected.

Fragment references work the same way: vault.shared-keys#openai_api_key reads the JSON secret shared-keys and returns its openai_api_key field.

> [!NOTE]
>
> Key Vault always soft-deletes. When Bifrost removes a secret it owns, the secret stays recoverable for the vault's retention period and its name stays reserved. If Bifrost later writes to the same name, it recovers the deleted secret first and then writes the new value, which is why read_and_write needs the Recover permission.

## Rotating secrets

Update the value in your secret manager - no Bifrost restart needed. Bifrost checks for updated secrets every hour in the background and picks up the new value automatically.

To apply a rotation immediately, call POST /api/vault/flush-cache. The endpoint requires a management bearer token and, in a [clustered deployment](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md), broadcasts the flush to all peers automatically.

Full details in the [API reference](https://docs.getbifrost.ai/api-reference/vault/flush-vault-secret-cache.md).
