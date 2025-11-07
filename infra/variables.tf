variable "location" {
  default = "eastus"
}

variable "resource_group_name" {
  default = "rg-aks-openai-demo"
}

variable "prefix" {
  default = "demoaks"
}

variable "aks_node_count" {
  default = 2
}

variable "admin_username" {
  default = "azureuser"
}
