output "artifact_registry_repository" {
  value = google_artifact_registry_repository.cloud_cost_repo.name
}

output "cloud_run_service_name" {
  value = google_cloud_run_v2_service.cloud_cost_api.name
}

output "service_account_email" {
  value = google_service_account.cloud_run_sa.email
}