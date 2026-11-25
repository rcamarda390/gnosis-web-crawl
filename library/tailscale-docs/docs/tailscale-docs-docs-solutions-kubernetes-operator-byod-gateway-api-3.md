---
title: "Use custom domains with Kubernetes Gateway API and Tailscale: Step 6: Configure ExternalDNS for automatic DNS management"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/kubernetes-operator-byod-gateway-api.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use custom domains with Kubernetes Gateway API and Tailscale: Step 6: Configure ExternalDNS for automatic DNS management."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-kubernetes-operator-byod-gateway-api.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-kubernetes-operator-byod-gateway-api-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-kubernetes-operator-byod-gateway-api-4.md
---

# Use custom domains with Kubernetes Gateway API and Tailscale

> Source: https://tailscale.com/docs/solutions/kubernetes-operator-byod-gateway-api.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use custom domains with Kubernetes Gateway API and Tailscale: Step 6: Configure ExternalDNS for automatic DNS management.

## Step 6: Configure ExternalDNS for automatic DNS management

ExternalDNS automates DNS record creation based on your Gateway resources. Configure it to watch for Gateways with specific labels and create authoritative records in your DNS resolver. This example demonstrates using [Pi-hole][xt-pihole] as your internal DNS resolver with local authoritative capabilities, providing both ad blocking and custom domain resolution within your tailnet.

Pi-hole needs to be accessible through your tailnet so that Tailscale devices can query it for DNS resolution and so ExternalDNS can manage its records. First, create a secret for the Pi-hole admin password:

```shell
kubectl create secret generic pihole-admin \
  --from-literal=password='your-secure-password' \
  -n tailscale
```

Install Pi-hole using Helm and expose it through Tailscale:

```shell
helm repo add pihole https://mojo2600.github.io/pihole-kubernetes/
helm repo update

helm install pihole pihole/pihole \
  --namespace tailscale \
  --set admin.existingSecret=pihole-admin \
  --set admin.passwordKey=password \
  --set serviceDns.mixedService=true \
  --set serviceDns.type=LoadBalancer \
  --set serviceDns.loadBalancerClass=tailscale \
  --set 'serviceDns.annotations.tailscale\.com/hostname=pihole-dns' \
  --set extraEnvVars.FTLCONF_dns_listeningMode=all
```

This configuration exposes Pi-hole's DNS service through Tailscale at pihole-dns.example.com.ts.net. With Pi-hole running and accessible through your tailnet, deploy ExternalDNS to manage its records. ExternalDNS watches your Gateway resources and automatically creates DNS records in Pi-hole that point your custom domains to the Gateway's Tailscale address:

## Step 6: Configure ExternalDNS for automatic DNS management (cont. 1)

```shell
helm repo add external-dns https://kubernetes-sigs.github.io/external-dns
helm repo update

helm install external-dns external-dns/external-dns \
  --namespace tailscale \
  --set provider=pihole \
  --set 'extraArgs[0]=--pihole-server=http://pihole-web.tailscale' \
  --set 'extraArgs[1]=--pihole-api-version=6' \
  --set 'extraArgs[2]=--gateway-label-filter=external-dns==enabled' \
  --set policy=sync \
  --set 'sources[0]=gateway-httproute' \
  --set 'domainFilters[0]=example.com' \
  --set-string env[0].name=EXTERNAL_DNS_PIHOLE_PASSWORD \
  --set env[0].valueFrom.secretKeyRef.name=pihole-admin \
  --set env[0].valueFrom.secretKeyRef.key=password
```

This configuration watches for Gateways labeled with external-dns: enabled, creates DNS records for hostnames in HTTPRoutes, and manages only records for the example.com domain.

## Step 7: Verify your configuration

After deploying all components, verify that your custom domain setup is working correctly. First, check that the Gateway resource has been successfully created and is ready to accept traffic:

```shell
kubectl get gateway custom-domain-gateway -n tailscale
```

The Gateway should show as Programmed with an address assigned. Once the Gateway is ready, confirm that your custom domain resolves correctly through the split DNS configuration you set up. From a device in your tailnet, run:

```shell
nslookup app.example.com
```

This should resolve to the IP address of your Envoy Gateway's Tailscale interface. Finally, test end-to-end connectivity to confirm that HTTPS traffic reaches your backend service through the Gateway:

```shell
curl https://app.example.com
```

You should receive a response from your backend service with a valid TLS certificate.

## Troubleshooting

If you encounter issues with your custom domain setup, refer to [Troubleshoot custom domains with Kubernetes Gateway API and Tailscale][docs-operator-byod-gateway-api-troubleshooting] for detailed troubleshooting guidance.
