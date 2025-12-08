 🏥 Sistema de Gestão – Clínica Aura Estética

Projeto Integrador desenvolvido no curso Programa Jovem Programador – SENAC.

Este projeto consiste em uma aplicação web para gestão administrativa de uma clínica estética, desenvolvida em Python utilizando o framework Flask, com foco no aprendizado de backend, organização de código e integração com banco de dados.

- Funcionalidades

Cadastro e gerenciamento de Produtos

Cadastro de Categorias

Gestão de Fornecedores

Controle de Usuários

Gerenciamento de Lotes com validade

Registro de Movimentações de estoque (entrada, saída e transferência)

Dashboard administrativo para centralizar o acesso às funcionalidades

- Tecnologias Utilizadas

Python

Flask

MySQL

Postman (para teste das rotas)

HTML5 e CSS3

Bootstrap (interface)

VSCode

🧠 Estrutura do Projeto

O projeto foi organizado seguindo boas práticas de separação de responsabilidades:

📁 projeto_integrador
 ├── 📁 models          # Modelos de dados
 ├── 📁 routes          # Definição das rotas
 ├── 📁 services        # Regras de negócio
 ├── 📁 templates       # Templates HTML
 ├── 📁 static          # Arquivos CSS
 ├── app.py             # Arquivo principal da aplicação
 ├── conn.py            # Conexão com o banco de dados
 └── script.sql         # Script do banco de dados

- Rotas e Testes

As rotas da aplicação foram testadas utilizando o Postman, facilitando a validação das requisições e respostas da API durante o desenvolvimento.

- Banco de Dados

O sistema utiliza MySQL para armazenar os dados da aplicação.
O script para criação das tabelas está disponível no arquivo script.sql.

- Como Executar o Projeto

Clone este repositório:

git clone https://github.com/meloalicia/projetointegrador-1.git


Crie e ative um ambiente virtual (opcional, mas recomendado):

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate


Instale as dependências:

pip install flask flask-cors mysql-connector-python


Configure o banco de dados no arquivo conn.py

Execute o projeto:

python app.py


Acesse no navegador:

http://localhost:5000

- Contexto Acadêmico

Este projeto foi desenvolvido como Projeto Integrador do curso
Programa Jovem Programador – SENAC, com o objetivo de aplicar na prática os conhecimentos adquiridos durante a formação.

- Aprendizados

Desenvolvimento backend com Flask

Organização de projetos em Python

Criação e teste de APIs

Integração com banco de dados MySQL

Uso do Postman para testes de rotas

Estruturação de aplicações web completas

- Considerações Finais

Este projeto representa um importante passo no processo de aprendizado em desenvolvimento web.
Ainda há espaço para melhorias futuras, mas o foco principal foi consolidar os fundamentos e boas práticas.
