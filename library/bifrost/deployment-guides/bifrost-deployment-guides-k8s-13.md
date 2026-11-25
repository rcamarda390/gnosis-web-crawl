---
title: "Terraform + k8s: Terraform + k8s (continued 24)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/k8s.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Terraform + k8s: Terraform + k8s (continued 24)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-k8s.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-k8s-12.md
---

# Terraform + k8s

> Source: https://docs.getbifrost.ai/deployment-guides/k8s.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terraform + k8s: Terraform + k8s (continued 24).

## Terraform + k8s (continued 24)

>               port = 8080
>             }
>             initial_delay_seconds = 10
>             period_seconds        = 5
>             timeout_seconds       = 3
>             failure_threshold     = 3
>           }
>         }
>
>         volume {
>           name = "bifrost-volume"
>           persistent_volume_claim {
>             claim_name = "bifrost-volume-claim"
>           }
>         }
>
>         volume {
>           name = "config-volume"
>           secret {
>             secret_name = kubernetes_secret.bifrost_config.metadata[0].name
>           }
>         }
>       }
>     }
>   }
>   depends_on = [kubernetes_secret.bifrost_config, kubernetes_persistent_volume_claim.bifrost_volume_claim]
> }
>
> # Service Configuration
> resource "kubernetes_service" "bifrost_service" {
>   metadata {
>     name      = local.service_name
>     namespace = kubernetes_namespace.bifrost_namespace.metadata[0].name
>     labels = {
>       app = local.service_name
>     }
>   }
>
>   spec {
>     selector = {
>       app = local.service_name
>     }
>
>     port {
>       name        = "http"
>       port        = 80
>       target_port = 8080
>       protocol    = "TCP"
>     }
>
>     type = "ClusterIP"
>   }
> }
> ```
