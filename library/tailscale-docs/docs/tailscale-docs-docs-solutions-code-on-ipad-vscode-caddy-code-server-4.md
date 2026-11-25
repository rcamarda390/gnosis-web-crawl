---
title: "Code on iPad using Visual Studio Code, Caddy, and code-server: Conclusion"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/code-on-ipad-vscode-caddy-code-server.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Code on iPad using Visual Studio Code, Caddy, and code-server: Conclusion."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-code-on-ipad-vscode-caddy-code-server.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-code-on-ipad-vscode-caddy-code-server-3.md
---

# Code on iPad using Visual Studio Code, Caddy, and code-server

> Source: https://tailscale.com/docs/solutions/code-on-ipad-vscode-caddy-code-server.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Code on iPad using Visual Studio Code, Caddy, and code-server: Conclusion.

## Conclusion

You can now access your VS Code instance from anywhere. You can code from a café near your home or from the other side of the world. And it's only accessible over Tailscale.

Since you'll be developing on this device, it'll have access to sensitive information such as private code or private data. To keep things even more secure, you may want to restrict all access to the server to only be over Tailscale.

For more information on how to further lock down a server, [read our guide on Ubuntu and ufw][docs-secure-server-ubuntu].

[co-download]: /download

[docs-enabling-https]: /docs/how-to/set-up-https-certificates

[docs-install-linux]: /docs/install/linux

[docs-ip-and-dns-addresses]: /docs/concepts/ip-and-dns-addresses

[docs-magicdns]: /docs/features/magicdns

[docs-secure-server-ubuntu]: /docs/how-to/secure-ubuntu-server-with-ufw

[docs-tailnet-name]: /docs/concepts/tailnet-name

[docs-tailscaled]: /docs/reference/tailscaled

[xt-gh-code-server-expose]: https://github.com/coder/code-server/blob/main/docs/guide.md#expose-code-server

[xt-gh-code-server-releases]: https://github.com/coder/code-server/releases

[xt-gh-code-server]: https://github.com/coder/code-server

[xt-vs-code]: https://code.visualstudio.com
