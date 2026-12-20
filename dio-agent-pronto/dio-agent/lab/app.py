"""
Laboratório — versão VULNERÁVEL (NÃO use em produção).

Este arquivo existe só para demonstrar, em ambiente de laboratório, uma falha de
SQL Injection no login. A versão corrigida está em app_seguro.py.

O problema está em montar a consulta SQL concatenando o que a pessoa digitou:
o conteúdo digitado vira parte do comando SQL, e não apenas um dado.
"""

import sqlite3


def criar_banco():
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE usuarios (id INTEGER, usuario TEXT, senha TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES (1, 'admin', 'secreta123')")
    conexao.commit()
    return conexao


def login_vulneravel(conexao, usuario, senha):
    cursor = conexao.cursor()

    # FALHA: a entrada do usuário é concatenada direto na string SQL.
    # Se 'usuario' for algo como:  admin' --
    # o resto da consulta (a checagem da senha) é comentado e o login passa.
    query = (
        "SELECT * FROM usuarios "
        "WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    )
    print("SQL executado:", query)

    cursor.execute(query)
    return cursor.fetchone()


if __name__ == "__main__":
    conexao = criar_banco()

    print("--- Login legítimo ---")
    print(login_vulneravel(conexao, "admin", "secreta123"))

    print("\n--- Tentativa de injeção (senha errada, mas o login passa) ---")
    print(login_vulneravel(conexao, "admin' --", "qualquer_coisa"))
