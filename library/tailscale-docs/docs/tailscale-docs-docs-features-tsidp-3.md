---
title: "tsidp: Deploy a tsidp instance"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tsidp.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsidp: Deploy a tsidp instance."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tsidp.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tsidp-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tsidp-4.md
---

# tsidp

> Source: https://tailscale.com/docs/features/tsidp.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsidp: Deploy a tsidp instance.

## Deploy a tsidp instance

The tsidp source code is at [https://github.com/tailscale/tsidp][xt-github-tailscale-tsidp]. We recommend that you use the pre-built Docker image, as shown in the following steps.

1. On a device in your tailnet that is running Docker, create a folder that you want to use for tsidp and make it the active working directory.

2. Create a compose.yaml file and use the following template for its content:

   ```yaml
   services:
     tsidp:
       container_name: tsidp
       image: ghcr.io/tailscale/tsidp:latest
       volumes:
         - tsidp-data:/data
       environment:
         - TAILSCALE_USE_WIP_CODE=1 # tsidp is experimental - needed while version <1.0.0
         - TS_STATE_DIR=/data # store persistent tsnet and tsidp state
         - TS_HOSTNAME=idp # Hostname on tailnet (becomes idp.your-tailnet.ts.net)
         - TSIDP_ENABLE_STS=1 # Enable OAuth token exchange
   volumes:
     tsidp-data:
   ```

3. Create the TS_ADVERTISE_TAGS environment variable and assign it the tag that you created earlier, in your tailnet policy file:

   ```shell
   export TS_ADVERTISE_TAGS=tag:tsidp
   ```

4. Create the TS_AUTHKEY environment variable and assign it the auth key that you created earlier:

   ```shell
   export TS_AUTHKEY=<your-auth-key>
   ```

   Replace <your-auth-key> with your auth key. Alternatively, if you created an OAuth client, replace <your-auth-key> with the OAuth client secret.

5. Run the tsidp binary:

   ```shell
   docker compose up -d
   ```

6. (Optional) Stream output from stdout and stderr for the tsidp container:

   ```shell
   docker compose logs -f
   ```

   When you want to stop streaming the logs output, press CTRL+C.

   As part of the initialization, the tsidp binary generates a TLS certificate for the tsidp instance.

   > Note:
   >
   > If you're running tsidp for the first time, it might take a few minutes for the TLS certificate to generate. You might not be able to access the tsidp server until the certificate is ready.

## Deploy a tsidp instance (cont. 1)

7. After tsidp starts, from a device in your tailnet, open https://idp.<your-tailnet-dns-name>, replacing <your-tailnet-dns-name> with your actual [tailnet DNS name][docs-tailnet-name-tailnet-dns-name]. You can find your tailnet DNS name in the [DNS](https://console.tailscale.com/admin/dns) page of the admin console. For example, https://idp.cat-crocodile.ts.net.

Now that you have tsidp running in your tailnet, you can use it to manage credentials.
