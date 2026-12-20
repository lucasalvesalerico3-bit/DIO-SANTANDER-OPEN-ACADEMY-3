"""
Laboratório — versão CORRIGIDA.

Mesma funcionalidade de login, mas sem SQL Injection. A correção é usar uma
CONSULTA PARAMETRIZADA: o SQL tem espaços reservados (?), e os valores digitados
são passados separadamente. Assim o banco trata a entrada como DADO, nunca como
parte do comando SQL.
"""

import sqlite3


def criar_banco():
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE usuarios (id INTEGER, usuario TEXT, senha TEXT)")
    # Observação: em um sistema real, a senha nunca é guardada em texto claro.
    # Guarda-se um hash (ex.: bcrypt/argon2). Aqui fica simples só para o laboratório.
    cursor.execute("INSERT INTO usuarios VALUES (1, 'admin', 'secreta123')")
    conexao.commit()
    return conexao


def login_seguro(conexao, usuario, senha):
    cursor = conexao.cursor()

    # CORREÇÃO: placeholders (?) e os valores passados como parâmetros.
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()


if __name__ == "__main__":
    conexao = criar_banco()

    print("--- Login legítimo ---")
    print(login_seguro(conexao, "admin", "secreta123"))

    print("\n--- Mesma tentativa de injeção de antes (agora NÃO passa) ---")
    print(login_seguro(conexao, "admin' --", "qualquer_coisa"))
