---
title: "Create a secure connection to MongoDB Atlas: Confirm your connection requires Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/create-a-secure-connection-to-mongodb-atlas.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Create a secure connection to MongoDB Atlas: Confirm your connection requires Tailscale."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-create-a-secure-connection-to-mongodb-atlas.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-create-a-secure-connection-to-mongodb-atlas-4.md
---

# Create a secure connection to MongoDB Atlas

> Source: https://tailscale.com/docs/solutions/create-a-secure-connection-to-mongodb-atlas.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create a secure connection to MongoDB Atlas: Confirm your connection requires Tailscale.

## Confirm your connection requires Tailscale

1. On a device separate from your app connector, and on a different local area network than used by the app connector, disable the Tailscale client. You can disable the Tailscale client through the Tailscale client UI, or through the [tailscale down][docs-tailscale-down] command.

2. Run the following command (replace the placeholders with the values for your Atlas database):

   ```shell
   mongosh "mongodb+srv://<cluster-name>.<hash>.mongodb.net/" \
     --apiVersion 1 \
     --username <database-user-name>
   ```

   This command should fail to connect to your database, because the device will not be able to use the app connector due to Tailscale not running. If the device is not running Tailscale and it does successfully connect to your database, and you confirmed that the device has a different IP address than the app connector, that means your Atlas allowed IP addresses is too permissive. Check whether there are any IP addresses that should not have access and remove them.

   > Warning:
   >
   > If you can connect to your Atlas database on a device that is not running Tailscale and the device IP address is different from the app connector IP address, check your Atlas and tailnet policy file settings, and correct as needed. Otherwise, your database access is not secure.

After you confirm that the connection required Tailscale, remember to enable Tailscale on the client. You can enable the Tailscale client through the Tailscale client UI, or through the [tailscale up][docs-tailscale-up] command.

## Conclusion

In this guide you configured an app connector so that your tailnet clients can access a MongoDB Atlas database and anyone outside of your tailnet cannot access the database. You also ensured that a device needs Tailscale enabled to allow access.

To ensure that your tailnet users have high availability to your database, consider [adding another app connector][ar-start-app-connector] device so that a single point of app connector failure won't lock out Atlas access. If you add another app connector, remember to [add its egress IP address][ar-allowlist-app-connector] to the Atlas access list.

For more information about app connectors, refer to [App connectors][docs-app-connectors].

[ar-allowlist-app-connector]: #allowlist-app-connector

[ar-start-app-connector]: #start-app-connector

[docs-app-connectors-setup-requirements]: /docs/features/app-connectors/how-to/setup#requirements

[docs-app-connectors]: /docs/features/app-connectors

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-policy-syntax-autoapprovers]: /docs/reference/syntax/policy-file#autoapprovers

[docs-policy-syntax-grants]: /docs/reference/syntax/policy-file#grants

[docs-policy-syntax-node-attributes]: /docs/reference/syntax/policy-file#nodeattrs

[docs-syntax-groups]: /docs/reference/syntax/policy-file#groups

[docs-tags]: /docs/features/tags

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailscale-down]: /docs/reference/tailscale-cli#down

[docs-tailscale-set]: /docs/reference/tailscale-cli#set

[docs-tailscale-up]: /docs/reference/tailscale-cli/up

[xt-mongodb-atlas-configure-ips]: https://www.mongodb.com/docs/atlas/security/ip-access-list

[xt-mongodb-atlas-docs]: https://www.mongodb.com/docs/atlas/

[xt-mongodb-atlas]: https://www.mongodb.com/products/platform

[xt-mongodb-connection-string]: https://www.mongodb.com/docs/manual/reference/connection-string/

[xt-mongodb-dashboard]: https://www.mongodb.com

[xt-mongodb-shell]: https://www.mongodb.com/docs/mongodb-shell/
