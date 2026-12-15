# NEO QA integration candidate

Central reusable workflow and gate source pinned to b2e22066be52edfd3610a0cce9703a9dfca82e26. Existing CI jobs unchanged; final gate evaluates GitHub needs results for publication-safety, terraform-static. Offline publication safety and Terraform format only; no BigQuery live runtime or Terraform provider validation claim.

This is a CI aggregation check only, not security certification, provenance, runtime certification or deployment approval. No required status check configured. Review before merge.
