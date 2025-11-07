# AKS OpenAI Flask Demo

## Prerequisites
- Azure subscription
- Azure CLI logged in
- Terraform v1.x
- kubectl
- Azure DevOps service connection (or use `az` locally)

## Steps (high-level)
1. Update `infra/variables.tf` with your values.
2. `cd infra` and run:
   - `terraform init`
   - `terraform apply` (approve)
3. Build and push Docker image (pipeline will do this).
4. Store your Azure OpenAI key in Key Vault under secret name `openai-key`.
5. Run pipeline (Azure DevOps) or run manual `az` commands:
   - `az aks get-credentials` ...
   - `kubectl create secret generic openai-secret --from-literal=OPENAI_API_KEY="<value>"`
   - `kubectl apply -f k8s/*.yml`
6. Visit the App Gateway public IP output from terraform.

## Notes
- For production, use Secrets Store CSI Driver or Workload Identity instead of creating k8s secrets from pipeline.
- For TLS, configure App Gateway SSL certs and update ingress rules.

