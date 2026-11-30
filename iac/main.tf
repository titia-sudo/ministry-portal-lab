terraform {
  required_providers {
    local = {
      source = "hashicorp/local"
    }
  }
}

resource "local_file" "environment" {
  filename = "${path.module}/environment.txt"
  content  = "Ministry Portal - Development\n"
}
