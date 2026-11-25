---
title: "tsrecorder: View recordings"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tsrecorder.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsrecorder: View recordings."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tsrecorder.md
---

# tsrecorder

> Source: https://tailscale.com/docs/features/tsrecorder.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsrecorder: View recordings.

## View recordings

You can review recordings in the Tailscale admin console or retrieve them directly from your storage backend. tsrecorder also includes an optional web UI for browsing and replaying recorded sessions. If you enable the UI, configure your [tailnet policy file][docs-tailnet-policy-file] to restrict access to port 443 on the recorder so that only authorized users can view recordings. For more information about configuring the web UI including tailnet policy file examples, refer to [Deploy a session recorder in your Kubernetes cluster][docs-deploy-tsrecorder].

[co-contact-sales]: /contact/sales

[docs-deploy-tsrecorder]: /docs/kubernetes-operator/recorder/deploy-tsrecorder

[docs-kubectl-recording]: /docs/kubernetes-operator/recorder/kubectl-session-recording

[docs-session-recording-s3]: /docs/features/tailscale-ssh/how-to/session-recording-s3

[docs-ssh-session-recording]: /docs/features/tailscale-ssh/tailscale-ssh-session-recording

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailscale-pam]: /docs/privileged-access-management/session-logs
