output "acr_login_server" {
  value = azurerm_container_registry.acr.login_server
}

output "aks_kube_config" {
  value = azurerm_kubernetes_cluster.aks.kube_config.0.raw_kube_config
  sensitive = true
}

output "appgw_public_ip" {
  value = azurerm_public_ip.appgw_pip.ip_address
}
