---
title: "Webhooks: Signing tokens (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhooks
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhooks: Signing tokens (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-2.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-4.md
---

# Webhooks

> Source: https://docs.gitlab.com/user/project/integrations/webhooks · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Webhooks: Signing tokens (cont. 1).

## Signing tokens (cont. 1)

1. Retrieve the webhook-id, webhook-timestamp, and webhook-signature header values.
1. Split the webhook-signature value on spaces to get the list of signatures.
1. Construct the message string: "{message_id}.{timestamp}.{body}".
1. Decode the signing token: strip the whsec_ prefix, then base64-decode the remainder.
1. Compute the HMAC-SHA256 digest using the decoded key.
1. Encode the digest as base64 and prefix with v1,.
1. Check whether the computed signature matches any entry in the signature list.
   Use a constant-time comparison to prevent timing attacks.

Example in Ruby:

```ruby
require 'base64'
require 'openssl'

def valid_signature?(signing_token, message_id, timestamp, body, received_signatures)
  raw_key = Base64.strict_decode64(signing_token.delete_prefix('whsec_'))
  message = "#{message_id}.#{timestamp}.#{body}"
  digest = OpenSSL::HMAC.digest('sha256', raw_key, message)
  expected = "v1,#{Base64.strict_encode64(digest)}"
  received_signatures.split(' ').any? do |sig|
    ActiveSupport::SecurityUtils.secure_compare(expected, sig)
  end
end
```

Example in Python:

```python
import base64
import hashlib
import hmac

def valid_signature(signing_token, message_id, timestamp, body, received_signatures):
    raw_key = base64.b64decode(signing_token.removeprefix('whsec_'))
    message = f"{message_id}.{timestamp}.{body}".encode('utf-8')
    digest = hmac.new(raw_key, message, hashlib.sha256).digest()
    expected = "v1," + base64.b64encode(digest).decode('utf-8')
    return any(
        hmac.compare_digest(expected, sig)
        for sig in received_signatures.split(' ')
    )
```

#### Backward compatibility

The signing token works alongside the existing secret token. You can configure both on the same webhook:

- The X-Gitlab-Token header is still sent if a secret token is configured.
- The webhook-signature and webhook-id headers are sent if a signing token is configured.

## Signing tokens (cont. 2)

To migrate an existing webhook using the secret token to a signing token without downtime, configure both tokens on the same
webhook during the transition. Update your receiver to verify the signature when webhook-signature is
present and fall back to the secret token otherwise.

Once your receiver handles signatures correctly, you can remove the secret token from the webhook settings.

#### Security considerations

To prevent replay attacks, validate that the timestamp in webhook-timestamp is recent before processing the payload.

The signing token is never returned by the API.

## Mask sensitive portions of webhook URLs

Mask sensitive portions of webhook URLs to enhance security.
Masked portions are replaced with configured values when webhooks are executed, are not logged, and
are encrypted at rest in the database.

To mask sensitive portions of a webhook URL:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Settings > Webhooks.
1. In URL, enter the full URL of the webhook.
1. To define masked portions, select Add URL masking.
1. In Sensitive portion of URL, enter the part of the URL you want to mask.
1. In How it looks in the UI, enter the value to display instead of the masked portion.
   Variable names must contain only lowercase letters (a-z), numbers (0-9), or underscores (_).
1. Select Save changes.

The masked values appear hidden in the UI.
For example, if you've defined variables path and value, the webhook URL can look like this:

```plaintext
https://webhook.example.com/{path}?key={value}
```
