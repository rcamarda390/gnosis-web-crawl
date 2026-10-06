---
title: "Terraform + k8s: Terraform + k8s (continued 20)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/k8s.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Terraform + k8s: Terraform + k8s (continued 20)."
relates_to: ["bifrost-deployment-guides-k8s", "bifrost-deployment-guides-k8s-12", "bifrost-deployment-guides-k8s-14"]
---

# Terraform + k8s

> Source: https://docs.getbifrost.ai/deployment-guides/k8s.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Terraform + k8s: Terraform + k8s (continued 20).

## Terraform + k8s (continued 20)

    ## 4. Service Configuration

    Create a Kubernetes service to expose the Bifrost deployment.

    ```terraform theme={null}
    resource "kubernetes_service" "bifrost_service" {
      metadata {
        name      = local.service_name
        namespace = kubernetes_namespace.bifrost_namespace.metadata[0].name
        labels = {
          app = local.service_name
        }
      }

      spec {
        selector = {
          app = local.service_name
        }

        port {
          name        = "http"
          port        = 80
          target_port = 8080
          protocol    = "TCP"
        }

        type = "ClusterIP"
      }
    }
    ```

    ## Combined Resource Configuration

    Here's the Terraform resource configuration combining all components. Provider configuration and variable declarations remain in your Terraform project.
