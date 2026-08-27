variable "region" {
  default = "us-east-1"
}

locals {
  monitoring_api_key = "3b91d7f05c2e48a6b7d19f4c8e02a5d7"
}

resource "aws_db_instance" "demo" {
  identifier     = "demo-payments-db"
  engine         = "postgres"
  instance_class = "db.t3.micro"
  username       = "appadmin"
  password       = "Tr3ndD3mo-2026-noesreal"
}
