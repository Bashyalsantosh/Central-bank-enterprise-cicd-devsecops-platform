
module "network" {
  source = "./modules/network"

  name                 = "nrb-${var.environment}"
  vpc_cidr             = var.vpc_cidr
  public_subnet_cidrs  = var.public_subnet_cidrs
  private_subnet_cidrs = var.private_subnet_cidrs
}

resource "aws_security_group" "application" {
  name        = "nrb-${var.environment}-application-sg"
  description = "Internal banking application access"
  vpc_id      = module.network.vpc_id

  ingress {
    description = "Application API from inside VPC"
    from_port   = 8000
    to_port     = 8000
    protocol    = "tcp"
    cidr_blocks = [module.network.vpc_cidr]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "nrb-${var.environment}-application-sg"
  }
}

resource "aws_security_group" "database" {
  name        = "nrb-${var.environment}-database-sg"
  description = "PostgreSQL access only from application tier"
  vpc_id      = module.network.vpc_id

  ingress {
    description     = "PostgreSQL from application security group"
    from_port       = 5432
    to_port         = 5432
    protocol        = "tcp"
    security_groups = [aws_security_group.application.id]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "nrb-${var.environment}-database-sg"
  }
}
