# GitHub Actions Workflows

Workflows de CI/CD para automacao de pipelines com GitHub Actions.

## Workflows

### ansible-lint.yml
Valida a sintaxe e boas praticas dos playbooks Ansible.
Executa automaticamente em todo push que alterar arquivos .yml.

### docker-deploy.yml
Faz o build da imagem Docker e publica no DockerHub.
Executa automaticamente em push na branch main.

### terraform-check.yml
Valida o codigo Terraform com terraform fmt e terraform validate.
Executa automaticamente em todo push que alterar arquivos .tf.

## Como usar

Copie os arquivos de workflow para a pasta .github/workflows/ do seu repositorio.
Configure os secrets necessarios em Settings > Secrets > Actions:
- DOCKERHUB_USERNAME: seu usuario do DockerHub
- DOCKERHUB_TOKEN: seu token de acesso do DockerHub
- AWS_ACCESS_KEY_ID: sua chave de acesso AWS
- AWS_SECRET_ACCESS_KEY: sua chave secreta AWS
