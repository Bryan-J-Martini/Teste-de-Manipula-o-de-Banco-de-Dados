from conexao import criar_conexao, fechar_conexao
import bcrypt
import dados_sensíveis as ds

def cadastra_usuario(con, nome, senha):
    
    if usuario_existe(con, nome):
        print("Usuário já existe. Escolha outro nome de usuário.")
        return

    cursor = con.cursor()
    senha_criptografada = bcrypt.hashpw(senha.encode('utf-8'), bcrypt.gensalt())
    sql = "INSERT INTO usuarios(username, senha) values (%s, %s)"
    valores = (nome, senha_criptografada)
    cursor.execute(sql, valores)
    cursor.close()
    con.commit()

def usuario_existe(con, username):
    cursor = con.cursor()
    sql = "SELECT COUNT(*) FROM usuarios WHERE username = %s"
    cursor.execute(sql, (username,))
    resultado = cursor.fetchone()
    cursor.close()
    return resultado[0] > 0

def delete_user(con, nome):
    cursor = con.cursor()
    sql = "DELETE FROM usuarios WHERE username = %s;"
    valores = (nome,)
    cursor.execute(sql, valores)
    cursor.close()
    con.commit()

def verifica_usuario(con, username, senha):
    cursor = con.cursor()
    sql = "SELECT senha FROM usuarios WHERE username = %s"
    cursor.execute(sql, (username,))
    resultado = cursor.fetchone()

    if resultado:
        senha_armazenada = resultado[0]
        if bcrypt.checkpw(senha.encode('utf-8'), senha_armazenada.encode('utf-8')):
            print("Login bem-sucedido!")
            return True
        else:
            print("Senha incorreta.")
            return False
    else:
        print("Usuário não encontrado.")
        return False

def main():
    con = criar_conexao(ds.ip, ds.root, ds.senha, ds.banco)
    while True:
        print("1- Entrar\n2 - Cadastrar\n3 - Excluir\nSair")
        entrada = input()

        
        try:
            entrada = int(entrada)
        except ValueError:
            print("Por favor, digite um número válido.")
            continue


        if (entrada == 1):
            nome = input(str("Usuário: "))
            senha = input(str("Senha: "))

            verifica_usuario(con, nome, senha)

        elif (entrada == 2):
            nome = input(str("Usuário: "))
            senha = input(str("Senha: "))

            cadastra_usuario(con, nome, senha)
        
        elif (entrada == 3):
            nome = input(str("Usuário: "))
            
            delete_user(con, nome)
        
        else:
            break
        
    fechar_conexao(con)


if __name__ == "__main__":
    main()
    
