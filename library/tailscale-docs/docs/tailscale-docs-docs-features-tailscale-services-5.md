---
title: "Tailscale Services: Update a Service host configuration"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-services.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Services: Update a Service host configuration."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-6.md
---

# Tailscale Services

> Source: https://tailscale.com/docs/features/tailscale-services.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Services: Update a Service host configuration.

## Update a Service host configuration

You can update or modify a host's Service configuration using the tailscale serve command or by editing the Service configuration file directly. You should drain the host before modification.

To update an endpoint configuration for a given protocol, port, and path, run tailscale serve with the same flags. For example, to start an endpoint configured with HTTPS on port 443:

1. Run the following command to start an endpoint configured with HTTPS on port 443:

   ```shell
   tailscale serve --service="svc:web-server" --https=443 https://localhost:443
   ```

2. Then, check the configuration with tailscale serve get-config --all:

   ```json
   {
     "version": "0.0.1",
     "services": {
       "svc:web-server": {
         "endpoints": {
           "tcp:443": "https://localhost:443"
         }
       }
     }
   }
   ```

   To update the endpoint default path point to local port 8081:

3. Run the following command:

   ```shell
   tailscale serve --service="svc:web-server" --https=443 https://localhost:8081
   ```

4. Then, check the configuration with tailscale serve get-config --all:

   ```json
   {
   "version": "0.0.1",
     "services": {
       "svc:web-server": {
         "endpoints": {
           "tcp:443": "https://localhost:8081"
         }
       }
     }
   }
   ```

To run a different protocol on a port for a local resource, you need to remove the existing endpoint configuration on the port, then add the configuration again. For example, let's say you have an endpoint configured for my-web-app with HTTPS on port 443 pointed to a text example, but you need to update it to use HTTP instead of HTTPS:

1. Remove the endpoint configuration for port 443 by running the following command:

   ```shell
   tailscale serve --service="svc:my-web-app" --https=443 off
   ```

2. Then, re-run the tailscale serve command to set up the endpoint with HTTP:

   ```shell
   tailscale serve --service="svc:my-web-app" --http=443 http://localhost:8081
   ```

## Update a Service host configuration (cont. 1)

   The command returns output similar to the following:

   ```shell
   Available within your tailnet:

   http://web-server.king-grouse.ts.net:443/
   |-- text  "example"
   ```

## Configure a Service host using a configuration file

To configure a Service host using the [Service configuration syntax][docs-tailscale-services-configuration-file], you need to create a configuration file (such as serveconfig.json) that contains the configuration for the Service host. Note that when you use the configuration file method, you must configure each endpoint mapping, then advertise it as two separate steps.

1. Create a file named serveconfig.json that contains a [tailscale serve][docs-tailscale-serve] configuration. This example configures an endpoint for a local web server exposed on port 443 over HTTPS:

   ```json
   {
   "version": "0.0.1",
     "services": {
       "svc:web-server": {
         "endpoints": {
           "tcp:443": "https://localhost:443"
         }
       }
     }
   }
   ```

2. Use the tailscale serve set-config command to apply the configuration file:

   ```shell
   tailscale serve set-config --all serveconfig.json
   ```

3. Run the tailscale serve status command to verify your configuration:

   ```shell
   tailscale serve get-config --all
   ```

4. Advertise the endpoint:

   ```shell
   tailscale serve advertise svc:<service-name>
   ```

Your service host is now handling traffic for your Tailscale Service. You can validate this by running tailscale status --json | jq '.Self.CapMap."service-host"' to check the service-host status.
