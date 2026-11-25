---
title: "Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 7: Extend, monitor, and optimize "
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 7: Extend, monitor, and optimize ."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-10.md
---

# Connect GitHub CI/CD workflows to private infrastructure without public exposure

> Source: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 7: Extend, monitor, and optimize .

## Step 7: Extend, monitor, and optimize for production use cases (cont. 2)

```yaml
strategy:
  matrix:
    service: [database, api, frontend]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - name: Connect to Tailscale
      uses: tailscale/github-action@v4
      with:
        oauth-client-id: ${{ secrets.TS_OAUTH_CLIENT_ID }}
        oauth-secret: ${{ secrets.TS_OAUTH_SECRET }}
        tags: tag:ci

    - name: Test ${{ matrix.service }}
      run: |
        ./test-${{ matrix.service }}.sh
```

Each matrix job gets its own ephemeral connection, allowing parallel testing against your private infrastructure.

## Conclusion

Your GitHub Actions workflows now securely access private infrastructure through temporary, authenticated Tailscale connections that exist only during job execution. You've eliminated public exposure of internal services while maintaining the simplicity of GitHub's hosted runners and removing the operational overhead of self-hosted infrastructure.

The tshello demonstration, while basic, proves powerful capabilities that extend to production scenarios. Database migrations execute from GitHub Actions without exposing database ports. API integration tests run against internal staging environments. Deployment scripts access on-premises resources securely. Multi-cloud architectures where GitHub Actions orchestrate resources across providers work seamlessly.

The pattern of ephemeral, tagged access provides a security model that scales with your infrastructure complexity. Each connection is authenticated, authorized, and audited. The automatic cleanup ensures no lingering access. Your security team gains complete visibility through audit logs while your development team maintains deployment velocity.

This foundation enables advanced patterns like [blue-green deployments][xt-wikipedia-blue-green-deployment] to private Kubernetes clusters, automated security scanning of internal services, performance testing against production-like environments, and compliance workflows that access regulated systems. Each use case follows the same secure pattern you've implemented here.

[co-start]: /start

[docs-100.x-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-access-control]: /docs/features/access-control

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-ephemeral-nodes]: /docs/features/ephemeral-nodes

[docs-hello-tsnet-create-a-tsnet]: /docs/features/tsnet/how-to/create-basic-tsnet-app#create-a-tsnet-hello-world-program

[docs-magicdns]: /docs/features/magicdns

[docs-oauth-clients]: /docs/features/oauth-clients

[docs-tags]: /docs/features/tags

## Conclusion (cont. 1)

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailscale-github-action]: /docs/integrations/github/github-action

[docs-tailscale-github-action-cache-tailscale]: /docs/integrations/github/github-action#cache-tailscale-binaries

[docs-tailscale-identity]: /docs/concepts/tailscale-identity

[docs-tsnet]: /docs/features/tsnet

[xt-gh-account-and-profile]: https://docs.github.com/en/account-and-profile/reference/permission-levels-for-a-personal-account-repository

[xt-gh-actions]: https://docs.github.com/en/actions

[xt-gh-runner]: https://docs.github.com/en/actions/concepts/runners

[xt-gh-secure-github-runners]: https://github.com/tailscale-dev/secure-github-runners

[xt-gh-secure-runners]: https://docs.github.com/en/actions/concepts/runners/private-networking

[xt-gh-self-hosted-runners]: https://docs.github.com/en/actions/concepts/runners/self-hosted-runners

[xt-gh-workflow-syntax]: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax

[xt-go-syntax]: https://go.dev/ref/spec

[xt-go-tests]: https://go.dev/doc/tutorial/add-a-test

[xt-tailscale-go-whois]: https://pkg.go.dev/tailscale.com@v1.88.1/client/local#Client.WhoIs

[xt-wikipedia-blue-green-deployment]: https://en.wikipedia.org/wiki/Blue%E2%80%93green_deployment
