---
title: "Publishing Extensions: Verify a publisher"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Publishing Extensions: Verify a publisher."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-6.md
  - by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension-8.md
---

# Publishing Extensions

> Source: https://code.visualstudio.com/api/working-with-extensions/publishing-extension.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Publishing Extensions: Verify a publisher.

## Verify a publisher

You can become a verified publisher by verifying ownership of an eligible domain associated with your brand or identity. Once your publisher is verified, the Marketplace will add a verified badge to your extension details.

#### Prerequisites
To become verified, a publisher must have one or more extensions on the VS Marketplace for a minimum of 6 months, and the registration of the domain must also be at least 6 months old. Please wait until these criteria are met before applying for verification.

Verified publisher indicators in VS Code

To verify a publisher:

1. Go to the [Visual Studio Marketplace publisher management page](https://marketplace.visualstudio.com/manage).
2. In the pane on the left, select or create a publisher you wish to verify.
3. In the main pane, select the Details tab.

Publisher details tab location

4. In the Details tab, under the Verified domain section, type an eligible domain.

Publisher details tab with provided domain to verify

   > Note: Notice an asterisk (*) next to Details tab title after you start typing. Just like in VS Code, this indicates that you have unsaved changes. For the same reason, the Verify button is disabled yet.

5. Select Save and then Verify.

Saved domain to verify

   A dialog window will appear, providing you with instructions about adding a TXT record to your domain's DNS configuration.

TXT record verification

6. Follow the instructions to add the TXT record to your domain's DNS configuration.
7. Select Verify in the dialog window to validate that the TXT record has been successfully added.

Validation submitted

## Verify a publisher (cont. 1)

   Once your TXT record has been validated, the Marketplace team will review your request and let you know the result within 5 business days. The validation includes, but is not limited to: domain, website and extensions prerequisites for track record, content eligibility, legitimacy, trust and positive reputation.

If validation is passed, you will see the corresponding badge next to your publisher name in the Visual Studio Marketplace publisher management page:

Verified publisher manage

> Notes:
> - Any changes to the publisher display name will revoke the verified badge.
> - Any future [Terms of Use](https://cdn.vsassets.io/v/M190_20210811.1/_content/Microsoft-Visual-Studio-Marketplace-Terms-of-Use.pdf) or above mentioned validation violations from the publisher will revoke the verified badge.

## Eligible domains

Eligible domains meet the following criteria:

- You must be able to manage the DNS configuration settings and add a TXT record.
- It is not a subdomain ({subdomain}.github.io, {subdomain}.contoso.com, or similar).
- It must use an HTTPS protocol.
- It must be able to respond with an HTTP 200 status to a HEAD request.

## Extension pricing label

You can opt in to show a pricing label on your extension's Marketplace page to indicate that it is Free or Free Trial.

To show a pricing label, add the pricing property to your package.json. For example:

```json
{
  "pricing": "Free"
}
```

Allowed values are: Free and Trial (case-sensitive). When the pricing property is not specified, the default value is Free.

> [!NOTE]
> Make sure to use the vsce version >= 2.10.0 when publishing your extension for the pricing label to work.

## Extension Sponsor

You can opt in to sponsorship to give your users a way to support your work.

To show a sponsor link, add the sponsor property to your package.json. For example:

```json
"sponsor": {
  "url": "https://github.com/sponsors/nvaccess"
}
```

> [!NOTE]
> Make sure to use the vsce version >= 2.9.1 when publishing your extension for sponsorship to work.

The sponsor link will appear on your extension's page in Marketplace and VS Code in the extension details header:

Sponsor link in extension details page

We hope this will allow our users to fund the extensions that they depend on to improve the extension's performance, reliability, and stability.
