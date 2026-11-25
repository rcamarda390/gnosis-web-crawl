---
title: "Create a secure connection to MongoDB Atlas"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/create-a-secure-connection-to-mongodb-atlas.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Create a secure connection to MongoDB Atlas."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-create-a-secure-connection-to-mongodb-atlas-2.md
---

# Create a secure connection to MongoDB Atlas

> Source: https://tailscale.com/docs/solutions/create-a-secure-connection-to-mongodb-atlas.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create a secure connection to MongoDB Atlas.

Last validated Dec 4, 2025

## Introduction

Many Software as a Service (SaaS) applications require a list of allowed IP address ranges to restrict connectivity to only intended devices and users. If you connect to public Wi-Fi in places like hotels, airports, or cafés, you likely won't have application access due to the allowed IP address list not containing your IP address. For some organizations, when a new user joins the organization, an admin needs to add their IP address to the set of allowed IP addresses, which slows down onboarding of the user.

Tailscale [app connectors][docs-app-connectors] let you route SaaS applications through dedicated devices in your Tailscale network (known as a tailnet). Instead of maintaining an allowlist of all IP addresses in your tailnet, you maintain an allowlist of only the app connector IP addresses. Your users still have access if they work from a café, and new users in your tailnet have access as soon as they join your tailnet. You can use an app connector to securely connect to SaaS applications like a [MongoDB Atlas][xt-mongodb-atlas] database, and deny access to anyone that is not in your tailnet.

In this guide, you will update your [tailnet policy file][docs-tailnet-policy-file] to restrict access to a MongoDB Atlas database, configure and run an app connector to route requests to the database, and update the Atlas IP address list to allow access only through the app connector. When you finish this guide, you'll have set access restrictions to let only your tailnet users access the database.

## Prerequisites

Before you begin this guide you'll need the following:

* A MongoDB Atlas database. For information about MongoDB Atlas, refer to MongoDB's [What is MongoDB Atlas?][xt-mongodb-atlas-docs] topic.
* A user name and password for your Atlas database.
* A MongoDB Atlas role of Project Owner, so that you can edit the Atlas IP access list.
* Your Atlas connection string. This is in the form <cluster-name>.<hash>.mongodb.net. For example, cluster0.abcdef.mongodb.net. For information about retrieving your connection string, refer to [Find your MongoDB Atlas connection string][xt-mongodb-connection-string].
* A Tailscale account.  [Create an account](https://login.tailscale.com/start) if you don't have one already.
* A Linux device to use as an app connector for your tailnet. This solution will show you how to start this device as an app connector for Atlas. For now, ensure the device meets the app connector [requirements][docs-app-connectors-setup-requirements] and is already in your tailnet.
* A different device in your tailnet that has [MongoDB Shell][xt-mongodb-shell] installed. You will use this device to connect to your MongoDB Atlas database.
* A Tailscale role of either [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) so that you can edit your [tailnet policy file][docs-tailnet-policy-file].

## Step 1: Update your tailnet policy file

Configure your [tailnet policy file][docs-tailnet-policy-file] to securely route tailnet traffic to your Atlas database. You need to make the following updates to your tailnet policy file:

* Create a Tailscale group for your Atlas admins.
* Create a tag to use for your app connector devices, which will connect your tailnet users to your Atlas database.
* Configure auto approval of your app connector devices, so that when they join your tailnet, their routes to the Atlas database are automatically approved. This lets you set up an app connector device by running a single [tailscale up][docs-tailscale-up] command on the device.
* Create a grant that lets your tailnet users access the Atlas database.
* Define the set of domains for your specific MongoDB Atlas project. Your Atlas app connector uses these domains to route tailnet traffic to the Atlas database.

You need to be an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to edit a tailnet policy file.
