-- Banco de dados do exercício de CRUD (MySQL 8.0)
-- Uso: mysql -u SEU_USUARIO -p < schema.sql

CREATE DATABASE IF NOT EXISTS bdcrud
    DEFAULT CHARACTER SET utf8mb4;

USE bdcrud;

CREATE TABLE IF NOT EXISTS vendas (
    id_venda     INT AUTO_INCREMENT PRIMARY KEY,
    nome_produto VARCHAR(100)  NOT NULL,
    valor        DECIMAL(10,2) NOT NULL CHECK (valor >= 0)
);

-- Consulta para conferir os registros
SELECT * FROM bdcrud.vendas;
