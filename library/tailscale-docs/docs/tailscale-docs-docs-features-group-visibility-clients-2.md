---
title: "Group visibility on Tailscale clients: Create the node attribute"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/group-visibility-clients.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Group visibility on Tailscale clients: Create the node attribute."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-group-visibility-clients.md
---

# Group visibility on Tailscale clients

> Source: https://tailscale.com/docs/features/group-visibility-clients.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Group visibility on Tailscale clients: Create the node attribute.

## Create the node attribute

Add a [node attribute][docs-policy-file-node-attributes] (nodeAttrs) that grants application layer access of the tailscale.com/visible-groups capability for devices that you target.

1. Create a nodeAttr field.
2. Within the nodeAttr field, create a target field, and assign its array value. If you created a tag, assign that as the value. Otherwise, assign a set of users, hosts, or IP addresses.
3. Also within the nodeAttr field, create an app field.
4. Within the app field, create a tailscale.com/visible-groups field, which is the app capability you are going to assign to your devices.
5. Within the tailscale.com/visible-groups field, create a groups array and assign it the set of groups that you want to make visible to your devices. The set of groups can be a single wildcard entry \["*"] to make all groups visible, or can be a list of groups.

   > Note:
   >
   > The tailnet policy file validation does not check whether any of the groups exist in your tailnet.

Your entry for the node attribute should be similar to:

```json
"nodeAttrs": [
  {
    "target": ["tag:prod"],
	// If not using a tag, use the following format for the target instead:
	// "target": ["my-prod-app", "100.123.123.123", ...],
      "app": {
      "tailscale.com/visible-groups": [
        {
	      // "groups": ["*"] // to match all groups
          "groups": [
            "group:engineering",        # group defined in policy file
            "group:sales@example.com",  # synced group
            "group:support@example.com" # synced group
          ]
        }
      ]
	}
  }
]
```

## Verify group visibility using the Tailscale CLI

On a device that has the node-attr-visible-groups node attribute, you can verify group visibility by running the [tailscale status][docs-tailscale-cli-status] command:

```shell
tailscale status -json
```

The output contains a Groups field that lists a user's group membership:

```json {10-13}
{
  [...]

  "User": {
    "1234567890": {
      "ID": 1234567890,
      "LoginName": "amelie@example.com",
      "DisplayName": "Amelie Pangolin",
      "ProfilePicURL": "https://example.com/a/1122334455",
      "Groups": [
        "group:engineering",
        "group:sales@example.com"
      ]
    },

    [...]
  },

[...]
}
```

## Verify group visibility using tsnet

[tsnet][docs-tsnet] is a library that lets you embed Tailscale inside a Go program. You can modify the [Hello tsnet][docs-create-basic-tsnet-app] example to also report group membership.

```go {15}
[...]

log.Fatal(http.Serve(ln, http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
  who, err := lc.WhoIs(r.Context(), r.RemoteAddr)
    if err != nil {
      http.Error(w, err.Error(), 500)
			return
    }
    fmt.Fprintf(w, "<html><body><h1>Hello, world!</h1>\n")
    fmt.Fprintf(w, "<p>You are <b>%s</b> from <b>%s</b> (%s)</p>",
      html.EscapeString(who.UserProfile.LoginName),
	  html.EscapeString(who.UserProfile.LoginName),
      html.EscapeString(firstLabel(who.Node.ComputedName)),
        r.RemoteAddr)
    fmt.Fprintf(w, "<p><strong>Your Groups:</strong> %s</p>", strings.Join(who.UserProfile.Groups, ", "))

[...]
```

[docs-control-data-planes-control-plane]: /docs/concepts/control-data-planes#control-plane

[docs-create-basic-tsnet-app]: /docs/features/tsnet/how-to/create-basic-tsnet-app

[docs-policy-file-groups]: /docs/reference/syntax/policy-file#groups

[docs-policy-file-node-attributes]: /docs/reference/syntax/policy-file#node-attributes

[docs-tags]: /docs/features/tags

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailscale-cli-status]: /docs/reference/tailscale-cli#status

[docs-tailscale-cli]: /docs/reference/tailscale-cli

[docs-tailscale-identity]: /docs/concepts/tailscale-identity

[docs-tsnet]: /docs/features/tsnet

[docs-user-group-provisioning]: /docs/features/user-group-provisioning

[xt-go-tailscale-ipn-localapi]: https://pkg.go.dev/tailscale.com/ipn/localapi
