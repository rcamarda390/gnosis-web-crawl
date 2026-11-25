---
title: "Create a secure connection to MongoDB Atlas: Step 3: Allowlist the app connector in Atlas"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/create-a-secure-connection-to-mongodb-atlas.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Create a secure connection to MongoDB Atlas: Step 3: Allowlist the app connector in Atlas."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-create-a-secure-connection-to-mongodb-atlas.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-create-a-secure-connection-to-mongodb-atlas-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-create-a-secure-connection-to-mongodb-atlas-5.md
---

# Create a secure connection to MongoDB Atlas

> Source: https://tailscale.com/docs/solutions/create-a-secure-connection-to-mongodb-atlas.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create a secure connection to MongoDB Atlas: Step 3: Allowlist the app connector in Atlas.

## Step 3: Allowlist the app connector in Atlas

Atlas permits client connections only from entries in the [Atlas access list][xt-mongodb-atlas-configure-ips]. Update the Atlas access list to use the egress IP addresses from your app connector.

First, get the IP address of your app connector from the Tailscale admin console.

1. Open the [Apps](https://console.tailscale.com/admin/apps) page of the admin console.
2. Select MongoDB Atlas.
3. In the Egress IPs section, copy the IP address.

   > Note:
   >
   > You can enter only one IP address at a time into the Atlas access list. If you have more than one Egress IP address, you need to individually copy and paste them to the Atlas IP access list.

Next, add the IP address to the Atlas list of allowed IP addresses.

1. In the [Atlas dashboard][xt-mongodb-dashboard], go to Project and make your Atlas project the active project, if it is not already.
2. In the sidebar, under Security, select Network Access, and then select IP Access List.
3. Select Add IP Address.
4. For Access List Entry, enter the app connector egress IP address that you copied from the Tailscale admin console.
5. (Optional) For Comment, enter any comment you'd like to keep for this IP address.
6. (Optional) Set a time limit for the duration of access allowed for this IP address.
7. Select Confirm.

If you have more IP addresses in your app connector's Egress IPs list, repeat this step to add them to the Atlas access list.

## Remove unneeded IP addresses from the Atlas access list

If your Atlas access list contains IP addresses that are not specific to your app connector, remove them. Otherwise, someone outside of your tailnet could access the database.

1. In the Network Access page, for any IP address that your want to delete, select Delete.
2. Select Delete again to confirm you want to delete it.

For more information about MongoDB Atlas IP access lists, refer to MongoDB's [Configure IP Access List Entries][xt-mongodb-atlas-configure-ips] topic.

Now that you configured your Atlas project to accept requests from only the specified IP address range, you can make a connection from a device in your tailnet.

## Step 4: Connect to your database

Use the device in your tailnet with mongosh installed to connect to your database. Use a device separate from the app connector device.

1. If the device is a Linux device, run the following [tailscale set][docs-tailscale-set] command so the client accepts the routes provided by the app connector:

   ```shell
   tailscale set --accept-routes
   ```

   Tailscale clients on other operating systems accept the routes by default.

2. Run the following (replace the placeholders with the values for your Atlas database):

   ```shell
   mongosh "mongodb+srv://<cluster-name>.<hash>.mongodb.net/" \
     --apiVersion 1 \
     --username <database-user-name>
   ```

   If the mongosh command succeeds, the mongosh prompt opens. To confirm you can connect to your database, run:

   ```shell
    show dbs;
   ```

   The command should provide a list the databases in your Atlas project, similar to:

   ```shell
   myDatabase     72.00 KiB
   admin         356.00 KiB
   local         997.79 MiB
   ```

When you finish using the mongosh prompt, enter exit to close the mongosh prompt.

Now that you've tested a connection from a separate device, try the same mongosh steps but first ensure that the separate device is running in a different LAN. If both the app connector and the separate device are using the same LAN, their IP addresses are in the same IP address that you allowlisted. If the separate device runs on a different local area network, it uses an IP address different than the app connector IP address. If the device is on a different LAN and still successfully connects to your Atlas database, that means you have successfully allowed access from the Atlas side.

Now you're ready to confirm that the connection requires Tailscale.
