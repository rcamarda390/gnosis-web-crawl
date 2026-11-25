---
title: "Install Tailscale with cloud-init: Vendor-specific cloud-init documentation"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/install/with-cloud-init.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Install Tailscale with cloud-init: Vendor-specific cloud-init documentation."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-install-with-cloud-init.md
---

# Install Tailscale with cloud-init

> Source: https://tailscale.com/docs/install/with-cloud-init.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Install Tailscale with cloud-init: Vendor-specific cloud-init documentation.

## Vendor-specific cloud-init documentation

This list of vendors is not exhaustive; if you don't find your preferred cloud provider here, try searching its documentation for "cloud-init" to find how to enter your cloud-config data. The summaries here are provided as a starting point, but more information is available at each of the links below.

## Vendor-specific cloud-init documentation (cont. 1)

* [Amazon EC2][xt-aws-ec2-pass-user-data]\
  Add the cloud-config info in the User data field under Advanced details when launching a new instance from the web dashboard, or provide a file path with the --user-data flag of the aws command line tool.
* [Google Cloud][xt-google-create-instance]\
  Specify a cloud-config file path with the --metadata-from-file flag and the user-data field of the gcloud command line tool.
* [Microsoft Azure][xt-entra-cloud-init]\
  Specify a cloud-config file path as a parameter to the --custom-data flag of the az command line tool.
* [Digital Ocean][xt-digital-ocean-provide-user-data]\
  Open Advanced Options from the Droplet creation web dashboard and provide cloud-config info after selecting Add Initialization scripts, or specify a path to the --user-data or --user-data-file flags of the doctl command line tool.
* [Vultr][xt-vultr-deploy-cloudinit-userdata]\
  Add cloud-config data by checking the Enable Cloud-Init User-Data box in the Additional Features section of the deployment page, or provide the data itself as an argument to the --userdata field of the vultr-cli command line tool.
* [Linode][xt-linode-add-user-data]\
  Provide cloud-config data in the Add User Data section of the Create Linode tool, or provide the base64-encoded cloud-config data as an argument to the --metadata.user_data flag of the linode-cli command line tool.
* [Oracle Cloud][xt-oracle-custom-scripts]\
  Provide cloud-config data or a cloud-config file from the web console by selecting Initialization Script in the Advanced Options section of the Custom Create workflow, or provide the base64-encoded cloud-config data as a value with the user-data key to the --node-metadata flag of the oci command line tool

- [Hetzner][xt-hetzner-cloud-config]\
  Provide cloud-config data in the Cloud config text box in the Cloud Console creation flow.

[ar-vendor-specific-cloud-init-documentation]: #vendor-specific-cloud-init-documentation

## Vendor-specific cloud-init documentation (cont. 2)

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-oauth-clients-get-authkey-utility]: /docs/features/oauth-clients#get-authkey-utility

[xt-aws-ec2-pass-user-data]: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html

[xt-cloudinit-datasources-supported]: https://docs.cloud-init.io/en/latest/reference/datasources.html#datasources-supported

[xt-cloudinit-distros]: https://docs.cloud-init.io/en/latest/reference/availability.html

[xt-digital-ocean-provide-user-data]: https://docs.digitalocean.com/products/droplets/how-to/provide-user-data/#providing-user-data

[xt-entra-cloud-init]: https://learn.microsoft.com/en-us/azure/virtual-machines/linux/using-cloud-init

[xt-gh-tailscale-tailgraft]: https://github.com/tailscale-dev/tailgraft

[xt-google-create-instance]: https://cloud.google.com/container-optimized-os/docs/how-to/create-configure-instance

[xt-hetzner-cloud-config]: https://community.hetzner.com/tutorials/basic-cloud-config

[xt-linode-add-user-data]: https://techdocs.akamai.com/cloud-computing/docs/add-user-data-when-deploying-a-compute-instance

[xt-oracle-custom-scripts]: https://docs.oracle.com/en-us/iaas/Content/ContEng/Tasks/contengusingcustomcloudinitscripts.htm

[xt-tailgraft]: https://tailscale.dev/blog/tailgraft

[xt-vultr-deploy-cloudinit-userdata]: https://www.vultr.com/docs/how-to-deploy-a-vultr-server-with-cloudinit-userdata
