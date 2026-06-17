# Jenkins Pipeline

Pipeline declarativa para automacao de deploy de infraestrutura com Terraform e Ansible.

## O que a pipeline faz

1. Checkout do codigo
2. Validacao do Terraform (fmt + validate)
3. Terraform plan
4. Aprovacao manual antes do apply
5. Terraform apply
6. Configuracao com Ansible

## Como usar

### 1. Configurar Jenkins
Instale os plugins: Git, Pipeline, Ansible, Terraform.

### 2. Criar credenciais
Configure as credenciais AWS e SSH no Jenkins em Credentials > System > Global credentials.

### 3. Criar a pipeline
Crie um novo item do tipo Pipeline e aponte para o Jenkinsfile deste repositorio.

### 4. Executar
Clique em Build Now para iniciar a pipeline.
