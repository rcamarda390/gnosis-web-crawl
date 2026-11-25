---
title: "Use custom domains with Kubernetes Gateway API and Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/kubernetes-operator-byod-gateway-api.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use custom domains with Kubernetes Gateway API and Tailscale."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-kubernetes-operator-byod-gateway-api-2.md
---

# Use custom domains with Kubernetes Gateway API and Tailscale

> Source: https://tailscale.com/docs/solutions/kubernetes-operator-byod-gateway-api.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use custom domains with Kubernetes Gateway API and Tailscale.

Last validated Jan 5, 2026

## Introduction

While Tailscale provides automatic DNS through MagicDNS with *.ts.net domains, you might need to use your own custom domains (such as app.example.com) for services exposed through your Tailscale network (known as a tailnet). For example, a custom domain is useful when migrating existing services to Tailscale, complying with organizational requirements for domain naming conventions, or terminating TLS with your own certificates rather than relying on Tailscale's built-in HTTPS.

This guide shows you how to integrate the [Kubernetes Gateway API][xt-k8s-gateway-api] with Tailscale to enable custom domains for your services with full [TLS termination][xt-tls-termination] at the Gateway level. You'll configure [Envoy Gateway][xt-envoy-gateway] as your Gateway API implementation to terminate TLS connections, use [ExternalDNS][xt-external-dns] to automatically manage DNS records in your internal DNS resolver, and [cert-manager][xt-cert-manager] to provision and renew TLS certificates. The Gateway terminates TLS using certificates for your custom domain, providing full control over the TLS configuration and certificate management.

The solution uses a DNS resolver with local authoritative records for your custom domain, letting you define domain records that exist only within your tailnet. This approach maintains [Tailscale's security model][co-security] while giving you complete control over domain names and TLS termination.

By the end of this guide, you'll have a fully automated system where creating a Gateway resource automatically provisions authoritative DNS records for your domain in your internal DNS resolver and obtains TLS certificates, enabling secure access to your services through custom domains across your tailnet.

## Introduction (cont. 1)

Architecture diagram showing traffic flow from Tailscale clients through MagicDNS to an internal DNS resolver with local authoritative records, then to Envoy Gateway terminating TLS and exposed via Tailscale LoadBalancer, routing to backend services in Kubernetes.

## Prerequisites

Before completing this guide, make sure you have the following:

* A Kubernetes cluster with administrative access
* [A Tailscale account](https://login.tailscale.com/start) with [Admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) access
* The [Tailscale Kubernetes Operator installed][docs-operator-install] in your cluster
* [OAuth credentials configured][docs-operator-oauth] for the Tailscale Kubernetes Operator
* [Envoy Gateway][xt-envoy-gateway] installed as your Gateway API implementation
* [ExternalDNS][xt-external-dns] deployed and configured with your DNS provider
* [cert-manager][xt-cert-manager] installed with a configured ClusterIssuer
* An internal DNS resolver with local authoritative capabilities (such as [CoreDNS][xt-coredns], [BIND][xt-bind], [Pi-hole][xt-pihole], or cloud provider private DNS zones) that:
  * Is accessible from your Tailscale devices (using a [subnet router][docs-subnets] if needed)
  * Can be managed by [ExternalDNS][xt-external-dns] to create authoritative records for your custom domain

## Step 1: Configure Tailscale split DNS

To resolve custom domains like app.example.com within your tailnet, you need to configure Tailscale's MagicDNS to forward queries for your domain to your internal DNS resolver. This [split DNS][docs-split-dns] configuration ensures that Tailscale devices can resolve your custom domains using local authoritative records while maintaining normal DNS resolution for other domains.

To configure split DNS:

1. Go to the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.
2. Select Add nameserver > Custom.
3. Enter the IP address of your internal DNS resolver that will hold authoritative records for your domain.
4. Enable Restrict to search domain.
5. Enter your custom domain (for example, example.com).
6. Save your changes.

With this configuration, when a Tailscale device queries app.example.com, MagicDNS forwards the request to your internal DNS resolver. ExternalDNS maintains authoritative DNS records in this resolver, pointing to the Tailscale hostname of your Envoy Gateway.
