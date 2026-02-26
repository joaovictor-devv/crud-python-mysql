# CRUD de Usuários - Python + MySQL

Este é um sistema CRUD desenvolvido para praticar integração entre Python e MySQL.

## O que o sistema faz?

- Criar usuários
- Listar usuários
- Atualizar usuários
- Deletar usuários

## Tecnologias usadas

- Python
- MySQL
- mysql-connector-python

## Como executar

1. Criar o banco no MySQL:

CREATE DATABASE crud_python;
USE crud_python;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL
);

2. Instalar dependência:

pip install -r requirements.txt

3. Rodar o sistema:

python main.py