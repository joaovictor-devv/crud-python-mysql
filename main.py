from database import conectar


def criar_usuario(nome, email):
    conexao = conectar()
    cursor = conexao.cursor()
    sql = "INSERT INTO usuarios (nome, email) VALUES (%s, %s)"
    valores = (nome, email)
    cursor.execute(sql, valores)
    conexao.commit()
    cursor.close()
    conexao.close()
    print("Usuário cadastrado com sucesso!")


def listar_usuarios():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()

    print("\nLista de Usuários:")
    for usuario in usuarios:
        print(f"ID: {usuario[0]} | Nome: {usuario[1]} | Email: {usuario[2]}")

    cursor.close()
    conexao.close()


def atualizar_usuario(id, nome, email):
    conexao = conectar()
    cursor = conexao.cursor()
    sql = "UPDATE usuarios SET nome=%s, email=%s WHERE id=%s"
    valores = (nome, email, id)
    cursor.execute(sql, valores)
    conexao.commit()
    cursor.close()
    conexao.close()
    print("Usuário atualizado com sucesso!")


def deletar_usuario(id):
    conexao = conectar()
    cursor = conexao.cursor()
    sql = "DELETE FROM usuarios WHERE id=%s"
    cursor.execute(sql, (id,))
    conexao.commit()
    cursor.close()
    conexao.close()
    print("Usuário deletado com sucesso!")


def menu():
    while True:
        print("\n===== MENU =====")
        print("1 - Criar usuário")
        print("2 - Listar usuários")
        print("3 - Atualizar usuário")
        print("4 - Deletar usuário")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome: ")
            email = input("Email: ")
            criar_usuario(nome, email)

        elif opcao == "2":
            listar_usuarios()

        elif opcao == "3":
            id = input("ID do usuário: ")
            nome = input("Novo nome: ")
            email = input("Novo email: ")
            atualizar_usuario(id, nome, email)

        elif opcao == "4":
            id = input("ID do usuário: ")
            deletar_usuario(id)

        elif opcao == "5":
            print("Encerrando sistema...")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    menu()