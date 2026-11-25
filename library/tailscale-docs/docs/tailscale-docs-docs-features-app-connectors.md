---
title: "How app connectors work"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/app-connectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use How app connectors work."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-app-connectors-2.md
---

# How app connectors work

> Source: https://tailscale.com/docs/features/app-connectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How app connectors work.

Last validated Oct 7, 2026

> Note: App connectors are available for [all plans](https://tailscale.com/pricing).

App connectors let you route your self-hosted applications and software as a service (SaaS) applications through dedicated devices in your Tailscale network (known as a tailnet). An app connector works like a [subnet router][docs-subnets] with the added benefit of routing your users and devices to applications by domain names instead of IP addresses, providing more reliable connectivity.

Additionally, you can use app connectors to accommodate additional needs related to application connectivity, monitoring, optimization, security, and reliability.

Application types

* Internally hosted resources.
* Cloud infrastructure or virtual private cloud (VPC).
* SaaS applications including Amplitude, Confluence, GitHub, Looker, Office 365, Salesforce, and Stripe.
* Managed platforms such as Mongo Atlas, Amazon RDS, and Planetscale.

Management options and benefits

* Centrally manage application access for your app connector devices instead of managing access to your applications for each individual device in the tailnet.
* Monitor activity for new or removed app connectors in your tailnet in the [configuration audit logs][docs-audit-logging].
* Monitor app connector and application traffic using third-party tools.
* Optionally restrict all application access through the app connector device by configuring IP allowlisting in your application settings. This ensures that only the permitted devices in your tailnet can access the application if they are granted access to the app connector.

Reliability options and benefits

* Deploy multiple app connector devices for the same application to provide redundancy.
* Choose how Tailscale selects among eligible connectors using the tailnet's [route selection option][docs-route-selection].

For deployment instructions, refer to [Set up high availability][docs-high-availability].

## How it works

Here are some terms and definitions for understanding how app connectors work.

* App connector: The general overall term for the feature, as well as the admin console settings that let you add and remove app connectors in your tailnet.
* App connector device: The Linux device in your tailnet designated for routing traffic to your application.
* Application: The self-hosted, cloud-based, or SaaS application to which the app connector device routes tailnet traffic.

Here's how you set up an app connector. For more information, refer to [Set up an app connector in your tailnet][docs-app-connectors-setup].

1. Configure your [tailnet policy file][docs-tailnet-policy-file] to define device permissions for the app connector in your tailnet, including tags.
2. Assign devices in your tailnet with the tag you configured to permit access to the app connector.
3. Configure a Linux device in your tailnet to act as the designated app connector that will route the traffic to the application. This device must have a public IP address, and IP forwarding must be enabled.
4. Configure the app connector in the admin console to specify the tag and the domain names for the applications.
5. Configure the application to manage additional access and security needs, including optional IP allowlisting to only permit requests from the app connector device IP addresses.

> Note:
>
> If you are using Infrastructure as Code (IaC) tools, such as [GitOps][docs-gitops] or [Terraform][docs-terraform-provider], to manage your tailnet policy file, you must manually define the app connectors and services in your policy file by following the steps above.

Here's how app connectors work at a high level, assuming access control policy only lets a specific group of users and devices in your tailnet access the application by way of the app connector.
