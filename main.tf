# INTENTIONALLY INSECURE Terraform for scanning practice. Do not apply.
provider "aws" {
  region = "eu-west-2"
}

resource "aws_s3_bucket" "public_data" {
  bucket = "devsecops-lab-public-data-example"
  acl    = "public-read"
}

resource "aws_security_group" "wide_open" {
  name        = "wide-open"
  description = "Intentionally open to the world"

  ingress {
    from_port   = 0
    to_port     = 65535
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
