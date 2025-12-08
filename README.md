# 🏥 Sistema de Gestão – Clínica Aura Estética

Projeto Integrador desenvolvido no curso **Programa Jovem Programador – SENAC**.

Este projeto consiste em uma aplicação web para **gestão administrativa de uma clínica estética**, desenvolvida em **Python** utilizando o framework **Flask**, com foco no aprendizado de backend, organização de código e integração com banco de dados.

---

## 📌 Funcionalidades

- Cadastro e gerenciamento de **Produtos**
- Cadastro de **Categorias**
- Gestão de **Fornecedores**
- Controle de **Usuários**
- Gerenciamento de **Lotes** com validade
- Registro de **Movimentações de estoque** (entrada, saída e transferência)
- **Dashboard administrativo** para centralizar o acesso às funcionalidades

---

## 🛠️ Tecnologias Utilizadas

- **Python**
- **Flask**
- **MySQL**
- **MySQL Connector Python**
- **Postman** (para teste das rotas)
- **HTML5**
- **CSS3**
- **Bootstrap**
- **VS Code**

---

## 🧠 Estrutura do Projeto

O projeto foi organizado seguindo boas práticas de separação de responsabilidades:

```text
📁 projeto_integrador
├── 📁 models        # Modelos de dados
├── 📁 routes        # Definição das rotas
├── 📁 services      # Regras de negócio
├── 📁 templates     # Templates HTML
├── 📁 static        # Arquivos CSS
├── app.py           # Arquivo principal da aplicação
├── conn.py          # Conexão com o banco de dados
├── script.sql       # Script do banco de dados
└── requirements.txt

🔗 Rotas e Testes

As rotas da aplicação foram testadas utilizando o Postman, permitindo validar requisições, respostas e regras de negócio durante o desenvolvimento.

💾 Banco de Dados

O sistema utiliza MySQL para armazenar os dados da aplicação.

O script para criação das tabelas está disponível no arquivo script.sql

A conexão com o banco é configurada no arquivo conn.py

🚀 Como Executar o Projeto
1️⃣ Clone o repositório
git clone https://github.com/meloalicia/projetointegrador-1.git

2️⃣ Acesse a pasta do projeto
cd projetointegrador-1

3️⃣ Crie e ative um ambiente virtual (opcional, mas recomendado)
python -m venv venv


Linux / Mac

source venv/bin/activate


Windows

venv\Scripts\activate

4️⃣ Instale as dependências
pip install -r requirements.txt


💡 O Bootstrap é utilizado via CDN nos templates HTML, não sendo necessário instalar via pip.

5️⃣ Configure o banco de dados

Crie o banco de dados no MySQL

Execute o arquivo script.sql

Configure usuário, senha e banco no arquivo conn.py

6️⃣ Execute a aplicação
python app.py

7️⃣ Acesse no navegador
http://localhost:5000
