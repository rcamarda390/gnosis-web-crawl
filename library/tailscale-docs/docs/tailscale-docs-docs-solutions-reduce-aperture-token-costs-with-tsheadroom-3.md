---
title: "Reduce AI token spend without changing your applications: Step 3: Confirm the device joined your tailnet (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Reduce AI token spend without changing your applications: Step 3: Confirm the device joined your tailnet (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom-4.md
---

# Reduce AI token spend without changing your applications

> Source: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Reduce AI token spend without changing your applications: Step 3: Confirm the device joined your tailnet (cont. 1).

## Step 3: Confirm the device joined your tailnet (cont. 1)

A working device returns {"action":"modify","request_body":{...}} in milliseconds, because each ml worker loaded its model at startup. On a fresh host, a request sent before the workers finish loading blocks for up to about 60 seconds while the first worker loads the model, then returns modify. For this large request, tsheadroom returns allow only when the caller cancels first, such as Aperture's timeout or curl --max-time. A well-formed short chat, tested next, returns allow because there is nothing worth compressing. Wait for the ML model preload complete log line, then retry.

To confirm the opposite case, send a short chat. It should return {"action":"allow"}.

```shell
curl -s -X POST http://tsheadroom.<tailnet-name>.ts.net/ -H 'Content-Type: application/json' \
  -d '{"request_body":{"model":"claude-sonnet-5-5","messages":[{"role":"user","content":"hi"}]}}'
```

You have finished this step when the large request returns modify and the short chat returns allow.

## Step 4: Define the hook in Aperture

Add tsheadroom to the hooks map in your Aperture configuration so Aperture can reach it. The hook receives no traffic until you enable it in the next step.

Open Administration > Configuration in the Aperture admin dashboard. Add the following entry to the top-level hooks map. Set url to the device URL [you confirmed earlier][ar-confirm-device].

To edit through the API instead:

1. Call GET http://<aperture-hostname>/api/config to get the complete configuration and its hash.
2. Add the hook to the returned configuration.
3. Send a JSON object to PUT http://<aperture-hostname>/api/config. Set config to the complete HuJSON configuration string and hash to the original hash. This replaces the complete configuration.

Aperture uses HuJSON, which supports comments and trailing commas. You can omit the explanatory comments in these examples.

```json
"hooks": {
  "headroom": {
    "url": "http://tsheadroom.<tailnet-name>.ts.net/",
    "fail_policy": "fail_open", // if tsheadroom is unreachable, send the request uncompressed
    "timeout": "30s",           // the entire latency budget for this hook
  },
},
```

Keep fail_policy at fail_open so an unreachable or slow hook does not block traffic. Set timeout to 30s to allow large requests to finish compression. The 5s default can time out and send the request uncompressed.

tsheadroom needs no apikey or authorization. Aperture reaches it over your tailnet, where your grants control access.

You have finished this step when Aperture accepts and saves the updated configuration.

## Step 5: Attach the hook to a grant

Add a grant that sends the request body to tsheadroom on the pre_request event. Start with one provider so you can verify compression before sending more traffic.

Add the following grant to your Aperture configuration.

```json
{
  "src": ["*"],
  "app": {
    "tailscale.com/cap/aperture": [
      {
        "models": "anthropic/**",   // start scoped to one provider. Widen to "**" after you verify
        "send_hooks": [
          {
            "name": "headroom",
            "events": ["pre_request"],
            "send": ["request_body"],
          },
        ],
      },
    ],
  },
},
```

The grant uses these fields:

* src: ["*"] matches every caller.
* models: "anthropic/**" limits this grant to one provider. Widen it after you verify compression.
* send_hooks sends request_body to the headroom hook on the pre_request event.

You only need to configure request_body in send. Aperture also sends model and session_id automatically. tsheadroom uses them to size compression and route requests from the same session consistently.

> Note:
>
> If you keep your access rules in the tailnet policy file instead of the Aperture configuration, that grant also needs a dst field, because policy-file grants require both a source and a destination ([grants syntax reference][docs-grants-syntax]).

You have finished this step when the configuration saves with the grant in place. The hook is now live.
