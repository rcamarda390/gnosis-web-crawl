---
title: "Reduce AI token spend without changing your applications: Step 1: Generate a Tailscale auth key"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Reduce AI token spend without changing your applications: Step 1: Generate a Tailscale auth key."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom-3.md
---

# Reduce AI token spend without changing your applications

> Source: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Reduce AI token spend without changing your applications: Step 1: Generate a Tailscale auth key.

## Step 1: Generate a Tailscale auth key

tsheadroom joins your tailnet with a Tailscale auth key, which lets it authenticate the first time it starts with no interactive login. After it saves its identity to the state directory, restarts no longer need the key.

1. Open the [Keys](https://console.tailscale.com/admin/settings/keys) page in the admin console.
2. Select Generate auth key.
3. Give the key a description and an expiry, then select Generate key.
4. Copy the tskey-auth-... value right away and store it safely. You use it later as <ts-auth-key>.

You have finished this step when you hold a string that starts with tskey-auth-. Treat it as a secret, as the [auth keys documentation][docs-auth-keys] explains.

## Step 2: Deploy tsheadroom

Now you run tsheadroom on your Linux host. Docker Compose builds the service, installs Headroom, joins your tailnet, and serves the hook on port 80. When this step finishes, a device named tsheadroom is online and ready for Aperture to call.

Clone the repository and prepare its configuration:

```shell
git clone https://github.com/tailscale/tsheadroom.git
cd tsheadroom
cp .env.example .env
mkdir -p config && cp tsheadroom.config.example.json config/config.json
```

This creates the .env file you edit next and seeds config/config.json with the default compression settings.

Open .env and set these four values:

```shell
TS_AUTHKEY=<ts-auth-key>
TS_HOSTNAME=tsheadroom
HEADROOM_VARIANT=ml
POOL_SIZE=1  # ships as 4. Lower to 1 on a fresh host so the model downloads once, then raise after your first successful run
```

TS_AUTHKEY is the key you generated, and TS_HOSTNAME becomes the device name in your tailnet. HEADROOM_VARIANT=ml selects the compression that shrinks both tool output and prose, and installs headroom-ai[ml] in the image. POOL_SIZE sets the number of workers, each of which holds its own copy of the model in memory.

Build and start the service:

```shell
docker compose up -d --build
```

The device identity and model cache live in named Docker volumes, so a restart never re-authenticates the device or downloads the model again. To update tsheadroom later, run git pull && docker compose up -d --build. The bundled docker-compose.yml runs the binary with -v, so the per-request logging you read at the end of this guide is on by default.

You have finished this step when docker compose logs -f shows the device joining the tailnet and the workers reporting ready. Under the ml variant, each worker loads the model at startup and logs ML model preload complete when it finishes, so the roughly 600 MB download happens where that log line appears, not on the first request.

## Step 3: Confirm the device joined your tailnet

Check that the device is online and answering before you touch Aperture. Testing tsheadroom by itself separates a device problem from an Aperture configuration problem.

First, open the [Machines](https://console.tailscale.com/admin/machines) page in the admin console and confirm a connected device named tsheadroom appears. Its URL is http://tsheadroom.<tailnet-name>.ts.net/. Replace <tailnet-name> with your tailnet name, the label that appears before .ts.net (for example, tail1a2b3c). You can find it on the [DNS](https://console.tailscale.com/admin/dns) page of the admin console. If you changed TS_HOSTNAME, use that name in the URL instead.

Next, from another device on the same tailnet, send a request shaped like the bulky tool output that tsheadroom compresses.

```shell
python3 - <<'PY' | curl -s -X POST http://tsheadroom.<tailnet-name>.ts.net/ -H 'Content-Type: application/json' -d @-
import json
big = json.dumps([{"id": i, "path": f"/src/m{i}.py", "status": "unchanged",
                   "hash": "deadbeef"*4} for i in range(400)])
print(json.dumps({"request_body": {"model": "claude-sonnet-5-5", "messages": [
    {"role": "user", "content": "list files"},
    {"role": "assistant", "content": [{"type": "tool_use", "id": "t1", "name": "ls", "input": {}}]},
    {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "t1", "content": big}]},
    {"role": "user", "content": "summarize"}]}}))
PY
```
