resource "google_artifact_registry_repository" "cloud_cost_repo" {
  location      = var.region
  repository_id = "cloud-cost-api"
  description   = "Docker repository for cloud cost monitoring api"
  format        = "DOCKER"

}