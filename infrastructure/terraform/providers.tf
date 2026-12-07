
provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Project     = "NRB-DevSecOps-Lab"
      Environment = var.environment
      ManagedBy   = "Terraform"
    }
  }
}
