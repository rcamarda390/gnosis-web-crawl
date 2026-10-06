---
title: "Migrating to Enterprise v2.0.0: Downgrading to v1.5.x After Running a 2.0 Prerelease (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/migration-guides/v2.0.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to Enterprise v2.0.0: Downgrading to v1.5.x After Running a 2.0 Prerelease (cont. 1)."
relates_to: ["bifrost-enterprise-migration-guides-v2-0-0", "bifrost-enterprise-migration-guides-v2-0-0-3"]
---

# Migrating to Enterprise v2.0.0

> Source: https://docs.getbifrost.ai/enterprise/migration-guides/v2.0.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to Enterprise v2.0.0: Downgrading to v1.5.x After Running a 2.0 Prerelease (cont. 1).

## Downgrading to v1.5.x After Running a 2.0 Prerelease (cont. 1)

```sql theme={null}
BEGIN;

-- 1. Recreate the legacy column.
ALTER TABLE enterprise_oidc_sessions
    ADD COLUMN IF NOT EXISTS encrypted_auth_token text;

-- 2. Collapse the split columns back into it: the ID token for the providers
--    that preferred it, the access token otherwise. Ciphertext copies verbatim,
--    so no decryption step is involved.
UPDATE enterprise_oidc_sessions s
SET encrypted_auth_token = CASE
        WHEN COALESCE(s.encrypted_id_token, '') <> ''
             AND LOWER(COALESCE(
                     (SELECT u.source_name FROM governance_users u WHERE u.id = s.user_id),
                     '')) IN ('google', 'okta', 'entra', 'auth0', 'generic')
        THEN s.encrypted_id_token
        ELSE COALESCE(s.encrypted_access_token, '')
    END
WHERE COALESCE(s.encrypted_id_token, '') <> ''
   OR COALESCE(s.encrypted_access_token, '') <> '';

-- 3. Drop the split columns.
ALTER TABLE enterprise_oidc_sessions
    DROP COLUMN IF EXISTS encrypted_id_token,
    DROP COLUMN IF EXISTS encrypted_access_token;

-- 4. Forget the migration so a later upgrade re-applies it.
DELETE FROM migrations
WHERE id = 'ent_split_oidc_session_auth_token_column';

COMMIT;
```

<Note>
  Sessions created or refreshed while you were on the prerelease hold both tokens, so step 2 has to pick one. It picks the token the v1.5.x code would have stored; a session whose cookie was minted against the other token type is rejected on its next refresh and that user signs in again. To avoid the question entirely, run `DELETE FROM enterprise_oidc_sessions;` in place of step 2 — every user signs in again, and no token has to be reconstructed.
</Note>

Running the script a second time is harmless: with the split columns already gone, step 2 errors and the whole transaction rolls back.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
