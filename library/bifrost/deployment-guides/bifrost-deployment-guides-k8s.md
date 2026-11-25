---
title: "Terraform + k8s"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/k8s.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Terraform + k8s."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-k8s-2.md
---

# Terraform + k8s

> Source: https://docs.getbifrost.ai/deployment-guides/k8s.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terraform + k8s.

> Deploy Bifrost as a service in Kubernetes clusters across AWS, Azure, and GCP using Terraform

Deploy Bifrost on Kubernetes using Terraform. This guide breaks down the deployment into individual components for better understanding.

> [!NOTE]
>
> Bifrost also provides a ready-to-use Terraform module that handles all the infrastructure setup for you.
> You can use it directly from GitHub:
>
> ```hcl theme={null}
> module "bifrost" {
>   source         = "github.com/maximhq/bifrost//terraform/modules/bifrost?ref=terraform/v0.1.0"
>   cloud_provider = "aws"          # "aws" | "gcp" | "azure" | "kubernetes"
>   service        = "eks"          # AWS: "ecs" | "eks", GCP: "gke" | "cloud-run", Azure: "aks" | "aci", K8s: "deployment"
>   region         = "us-east-1"
>   image_tag      = "latest"
> }
> ```
>
> See the [Terraform module README](https://github.com/maximhq/bifrost/tree/main/terraform) for full documentation and examples.

> [!NOTE]
>
> If you are using Postgres/MySQL for config and log store, you can skip the Volume configuration and permission changes sections.

> [!NOTE]
>
> If you use PostgreSQL for config_store or logs_store, ensure the target database is UTF8 encoded. See [PostgreSQL UTF8 Requirement](https://docs.getbifrost.ai/quickstart/gateway/setting-up.md#postgresql-utf8-requirement).

> [!NOTE]
>
> These examples assume that the appropriate cloud and Kubernetes providers are configured and that the referenced input variables are declared in your Terraform project.

> [!WARNING]
>
> Values written to kubernetes_secret resources are stored in Terraform state. Protect the state with encrypted remote storage and restricted access, or use an external secrets manager.

## Terraform + k8s (continued 1)

> [tab] AWS
>
> ## 1. Volume Configuration
>
> Create an EBS volume, persistent volume, and persistent volume claim for Bifrost data storage.
>
> > [!NOTE]
> >
> > This static persistent volume example is intended for standard EKS clusters using the Amazon EBS CSI driver (ebs.csi.aws.com). Install the EKS add-on before applying it. It does not apply to EKS Auto Mode, which uses a different provisioner and requires separate storage configuration and migration steps. Changing only the storage class is not sufficient.
>
> ```terraform theme={null}
> locals {
>   service_name = "bifrost-service"
> }
>
> resource "kubernetes_namespace" "bifrost_namespace" {
>   metadata {
>     name = var.namespace
>   }
> }
>
> resource "aws_ebs_volume" "bifrost_disk" {
>   availability_zone = "${var.region}${var.main_zone}"
>   size              = var.volume_size_gb
>   type              = "gp3"
>   encrypted         = true
>
>   tags = {
>     Name = "bifrost-disk"
>   }
>
>   lifecycle {
>     ignore_changes = [tags]
>   }
> }
>
> resource "kubernetes_persistent_volume" "bifrost_volume" {
>   metadata {
>     name = "bifrost-volume"
>   }
>   spec {
>     capacity = {
>       storage = "${var.volume_size_gb}Gi"
>     }
>     access_modes                     = ["ReadWriteOnce"]
>     persistent_volume_reclaim_policy = "Retain"
>     storage_class_name               = "gp3"
>     persistent_volume_source {
>       csi {
>         driver        = "ebs.csi.aws.com"
>         volume_handle = aws_ebs_volume.bifrost_disk.id
>         fs_type       = "ext4"
>       }
>     }
>     node_affinity {
>       required {
>         node_selector_term {
>           match_expressions {
>             key      = "topology.kubernetes.io/zone"
>             operator = "In"
>             values   = [aws_ebs_volume.bifrost_disk.availability_zone]
>           }
>         }
>       }
>     }
>   }
>   depends_on = [aws_ebs_volume.bifrost_disk]
>
>   lifecycle {
>     prevent_destroy = false
>   }
> }
>
