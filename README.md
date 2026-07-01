# cicd-pipeline

Repositorio de pipelines de CI/CD demonstrando versatilidade: duas aplicacoes diferentes (Node.js e Python), testadas automaticamente e implantadas em quatro provedores de nuvem distintos, alem de containers locais.

## Por que este projeto existe

A ideia central deste repositorio e mostrar que um mesmo conceito de pipeline pode ser adaptado para diferentes linguagens e diferentes ambientes de destino, sem perder a estrutura logica do processo de integracao e entrega continua.

Cada aplicacao passa pelas mesmas etapas fundamentais:

1. Lint do codigo
2. Testes automatizados com banco de dados real em container
3. Build da imagem Docker
4. Push da imagem para o DockerHub
5. Deploy no ambiente escolhido

## Aplicacoes

### node-app

Aplicacao backend em Node.js com Express, conectada a um banco MySQL. Possui testes automatizados com Jest e Supertest.

### python-app

Aplicacao backend em Python com Flask, conectada a um banco MySQL. Possui testes automatizados com Pytest.

Ambas as aplicacoes expoem as mesmas rotas: a rota principal para status e a rota health para verificar a conexao com o banco de dados.

## Estrutura do repositorio

O repositorio esta organizado em tres partes principais: apps com o codigo-fonte das aplicacoes, github-actions com os workflows separados por aplicacao e provedor de nuvem, e jenkins com os Jenkinsfiles de cada aplicacao.

Dentro de github-actions, cada aplicacao tem um workflow de CI local (ci-local.yml) e quatro workflows de deploy em nuvem: cd-aws.yml, cd-oci.yml, cd-azure.yml e cd-gcp.yml.

## Pipelines disponiveis

### CI Local

Roda automaticamente a cada push. Sobe um banco MySQL temporario como servico do GitHub Actions, instala dependencias, roda lint e testes, builda a imagem Docker, faz push para o DockerHub e sobe um container local de teste.

### CD para clouds

Pipelines de deploy manual ativados via workflow_dispatch, cada um especifico para o provedor de nuvem alvo.

- AWS: build e push para o Amazon ECR, deploy em instancia EC2 via SSH
- OCI: build e push para o DockerHub, deploy em instancia Compute via SSH
- Azure: build e push para o Azure Container Registry, deploy no Azure Container Instances
- GCP: build e push para o Artifact Registry, deploy no Cloud Run

### Jenkins

Pipeline declarativa equivalente ao CI local, com a adicao de uma etapa de aprovacao manual antes do deploy, simulando um fluxo de producao real.

## Secrets necessarios no GitHub

### Comuns
- DOCKERHUB_USERNAME
- DOCKERHUB_TOKEN

### AWS
- AWS_ACCESS_KEY_ID
- AWS_SECRET_ACCESS_KEY
- AWS_ECR_REGISTRY
- AWS_EC2_HOST
- AWS_SSH_PRIVATE_KEY

### OCI
- OCI_INSTANCE_HOST
- OCI_SSH_PRIVATE_KEY

### Azure
- AZURE_CREDENTIALS
- AZURE_ACR_NAME
- AZURE_ACR_USERNAME
- AZURE_ACR_PASSWORD
- AZURE_RESOURCE_GROUP

### GCP
- GCP_SA_KEY
- GCP_PROJECT_ID

## Como testar localmente

### Node.js
cd apps/node-app
npm install
npm test
docker build -t node-app .
docker run -p 3000:3000 node-app

### Python
cd apps/python-app
pip install -r requirements.txt
pytest tests/
docker build -t python-app .
docker run -p 5000:5000 python-app

## Tecnologias

![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white)
![OCI](https://img.shields.io/badge/Oracle_Cloud-F80000?style=for-the-badge&logo=oracle&logoColor=white)
![Azure](https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![GCP](https://img.shields.io/badge/GCP-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white)
