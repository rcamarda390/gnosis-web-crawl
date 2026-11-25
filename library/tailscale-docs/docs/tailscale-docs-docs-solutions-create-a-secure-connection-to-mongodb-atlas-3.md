---
title: "Create a secure connection to MongoDB Atlas: Set the Atlas domains"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/create-a-secure-connection-to-mongodb-atlas.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Create a secure connection to MongoDB Atlas: Set the Atlas domains."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-create-a-secure-connection-to-mongodb-atlas.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-create-a-secure-connection-to-mongodb-atlas-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-create-a-secure-connection-to-mongodb-atlas-4.md
---

# Create a secure connection to MongoDB Atlas

> Source: https://tailscale.com/docs/solutions/create-a-secure-connection-to-mongodb-atlas.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create a secure connection to MongoDB Atlas: Set the Atlas domains.

## Set the Atlas domains

Add your Atlas project domains to your connector, by adding a [node attribute][docs-policy-syntax-node-attributes] for the tag:atlas-app-connector tag that you created. Any device that you run for this app connector will use these domains to map client requests to your Atlas database.

Your Atlas connection string contains the MongoDB Atlas domain for your Atlas project, in the form of <cluster-name>.<hash>.mongodb.net. For example, cluster0.abcdef.mongodb.net. For that example, use *.abcdef.mongodb.net for your domain string in the following step. If you want to restrict access to only specific a specific cluster, you can use a domain string like cluster0.abcdef.mongodb.net.

Now that you have your Atlas domain, add it to your app connector's node attributes.

Add your Atlas domain to the app connector

Configure your app connector to handle the routing of database requests based on your Atlas domain.

1. Go to the [Visual editor](https://console.tailscale.com/admin/acls/visual) tab of the admin console.

2. Select Node attributes, and then select Add node attribute.

3. For Targets, select All users and devices.

4. (Optional) For Note, enter any note you'd like to keep for this node attribute.

5. For App, enter tailscale.com/app-connectors.

6. For Capability, enter the following (replacing <hash> with your connection string's hash):

   ```json
   {
     "connectors": [
       "tag:atlas-app-connector"
     ],
     "domains": [
       "*.<hash>.mongodb.net"
     ],
     "name": "Atlas"
   }
   ```

   If you want to specify a specific cluster instead of * for the domains entry, use "<cluster-name>.<hash>.mongodb.net"instead of "*.<hash>.mongodb.net".

7. Select Save node attribute.

Now that you configured your app connector for Atlas access, start your app connector device.

## Step 2: Start an app connector for Atlas

Run a device in your tailnet to securely route your user traffic to your MongoDB Atlas database.

> Warning:
>
> The app connector device must be running Linux, already added to your tailnet, have a public IP address, and IP port forwarding enabled, as described in the app connector [Requirements][docs-app-connectors-setup-requirements].

On your Linux device that you want to use as an app connect, run the following [tailscale up][docs-tailscale-up] command:

```shell
tailscale up --advertise-connector --advertise-tags=tag:atlas-app-connector
```

The --advertise-connector flag enables the device to route traffic for specific domains according to the configuration in the tailnet policy file. The --advertise-tags flag tells the Tailscale client to authenticate the device with the tag:atlas-app-connector tag.

By default, devices in a tailnet are occasionally required to re-authenticate to keep your network secure. To avoid DNS interruptions if the app connector device needs to re-authenticate, go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, select the  button next to the app connector device, then select Disable key expiry.

Now that your app connector is running and serving as an Atlas app connector, you can allowlist its IP address in Atlas to let your tailnet users access the database.
