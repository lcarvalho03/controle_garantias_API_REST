Aqui está a versão em português totalmente ajustada e alinhada com o mesmo layout e estrutura da versão em inglês:

Markdown
# 🛡️ Controle de Garantias — API REST

![Python](https://img.shields.io/badge/Python-3.12%2B-blue?style=for-the-badge&logo=python)
![Django](https://img.shields.io/badge/Django-6.0-092E20?style=for-the-badge&logo=django)
![Django REST Framework](https://img.shields.io/badge/DRF-3.17-red?style=for-the-badge&logo=django)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15%2B-336791?style=for-the-badge&logo=postgresql)
![JWT](https://img.shields.io/badge/JWT-SimpleJWT-black?style=for-the-badge&logo=jsonwebtokens)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

Uma API RESTful robusta, desenvolvida em **Python** e **Django REST Framework**, projetada para o gerenciamento eficiente e centralizado de garantias de produtos, prazos de expiração e categorias de bens.

---

## 📌 Visão Geral e Boas Práticas

Este repositório contém a implementação da API de **Controle de Garantias**. O projeto foi estruturado seguindo as melhores práticas de desenvolvimento com **Django** e **Django REST Framework**, com foco em manutenibilidade, testabilidade e separação clara de responsabilidades.

---

## 📐 Arquitetura & Padrões Adotados

O desenvolvimento deste sistema foi norteado pelos mais rigorosos padrões da engenharia de software moderna:

* **PEP 8 Compliance**: Todo o código segue rigidamente a convenção oficial de estilo da linguagem Python. O alinhamento e a qualidade do código são garantidos via **Pylint** e **django-stubs**.
* **Princípios SOLID**:
  * **Single Responsibility (SRP)**: Separação clara de responsabilidades entre modelos (`models.py`), serializadores (`serializers.py`), visões/regra de negócio e configurações.
  * **Open/Closed (OCP)**: Arquitetura aberta para extensões e fechada para modificações através do ecossistema extensível do Django REST Framework.
  * **Liskov Substitution (LSP)**: Utilização de abstrações padrão do DRF (`ModelSerializer`, `ModelViewSet`) garantindo contratos consistentes.
  * **Interface Segregation (ISP)**: DTOs e Serializadores enxutos com exposição seletiva de campos (`fields`, `read_only_fields`).
  * **Dependency Inversion (DIP)**: Injeção e inversão de controle gerenciadas pelo container de orquestração de dependências do Django ORM.
* **DRY (Don't Repeat Yourself)**: Reutilização de regras de negócio complexas através de propriedades calculadas dinâmicas nos modelos (`data_vencimento_garantia`, `garantia_vigente`).
* **Segurança da Informação & DevSecOps**:
  * Total desacoplamento de credenciais e chaves de criptografia via variáveis de ambiente (`python-decouple`).
  * Autenticação Stateless segura via **JWT (JSON Web Tokens)** com pares de chaves *Access* e *Refresh*.
  * Arquivos sensíveis e dados de conexão isolados fora do controle de versão via `.env`.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem**: Python 3.12+
* **Framework Principal**: Django 6.0
* **API Toolkit**: Django REST Framework (DRF)
* **Autenticação**: `djangorestframework-simplejwt`
* **Banco de Dados**: PostgreSQL
* **Painel Administrativo**: Django-Jazzmin (UI moderna e responsiva)
* **Configuração de Ambiente**: `python-decouple`
* **Qualidade de Código**: Pylint, Isort, Type-hinting (`django-stubs`)

---

## ⚙️ Configuração do Ambiente (.env)

Por razões de segurança, o arquivo `.env` **nunca deve ser versionado no repositório**. Crie um arquivo `.env` na raiz do projeto utilizando o modelo `.env.example`:

```env
# Configurações do Banco de Dados PostgreSQL
DB_NAME=garantias_db
DB_USER=postgres
DB_PASSWORD=sua_senha_segura
DB_HOST=localhost
DB_PORT=5432

# Chave Secreta do Django
SECRET_KEY=sua_chave_secreta_super_segura
🚀 Instalação e Execução
1. Clonar o Repositório
Bash
git clone [https://github.com/seu-usuario/controle-garantias-api.git](https://github.com/seu-usuario/controle-garantias-api.git)
cd controle-garantias-api
2. Criar e Ativar o Ambiente Virtual (venv)
Bash
# Linux/macOS
python3 -m venv venv
source venv/bin/activate

# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1
3. Instalar Dependências
Bash
pip install -r requirements.txt
4. Executar Migrações do Banco de Dados
Bash
python manage.py migrate
5. Criar Superusuário (Admin)
Bash
python manage.py createsuperuser
6. Iniciar o Servidor de Desenvolvimento
Bash
python manage.py runserver
Acesse o painel administrativo customizado com Jazzmin em: http://localhost:8000/admin/

🔑 Endpoints da API
Autenticação JWT
POST /api/token/ — Obter os tokens de Acesso (Access) e Renovação (Refresh).

POST /api/token/refresh/ — Renovar o token de acesso expirado.

Gestão de Categorias
GET /api/categorias/ — Listar todas as categorias.

POST /api/categorias/ — Criar uma nova categoria.

GET /api/categorias/{id}/ — Detalhes da categoria.

PUT / PATCH /api/categorias/{id}/ — Atualizar categoria.

DELETE /api/categorias/{id}/ — Remover categoria.

Gestão de Produtos e Garantias
GET /api/produtos/ — Listar todos os produtos.

POST /api/produtos/ — Cadastrar novo produto com garantia.

GET /api/produtos/{id}/ — Detalhes do produto.

PUT / PATCH /api/produtos/{id}/ — Atualizar dados do produto.

DELETE /api/produtos/{id}/ — Remover produto.

🧪 Exemplos de Uso via Requisições HTTP
1. Obter Token JWT (PowerShell)
PowerShell
Invoke-RestMethod -Uri "http://localhost:8000/api/token/" -Method Post -ContentType "application/json" -Body '{"username": "admin", "password": "sua_senha"}'
2. Consultar Produtos Autenticado (cURL)
Bash
curl -X GET http://localhost:8000/api/produtos/ \
     -H "Authorization: Bearer SEU_ACCESS_TOKEN_AQUI"
📄 Licença
Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.
