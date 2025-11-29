from models.usuario import Usuario
from conn import conectar

# listar todos os registros
def usuario_listar_todos():
    #montando o comando SQL 
    builder = Usuario.get_SQLBuilder()
    comandoSQL = builder.build_select()

    resultado = []
    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = [Usuario.from_db(item).to_dict() for item in dados]
        else:
            resultado = []

        cursor.close()
        conexao.close()  
        mensagem = f"Foram encontrados {registrosAfetados} registros"
    except Exception as e:
        mensagem = f"Erro ao localizar os usuários"
        print(f"{mensagem} ({e})")
    
    return resultado, mensagem

# listar apenas um registro filtrado pela PK
def usuario_lista_selecionado(id):
    #montando o comando sql 
    builder = Usuario.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.select_sql_and_values({"id": id})

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        dados = cursor.fetchone()
        registrosAfetados = cursor.rowcount

        # pegando os dados do banco e convertendo para objeto
        if dados:
            resultado = Usuario.from_db(dados).to_dict()
        else:
            resultado = None

        cursor.close()
        conexao.close()
        mensagem = f"Foram encontrados {registrosAfetados} registros"
        return resultado, mensagem
    except Exception as e:
        print(f"Erro ao localizar o usuário {id}# {e}")
        print(f"{mensagem} ({e})")
        return None, mensagem

# salva um novo registro
def usuario_salvar_novo(usuario):
    resultado = False
    if isinstance(usuario, Usuario):
        #montando o comando sql 
        builder = Usuario.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.insert_sql_and_values(usuario)

        try:    
            conexao = conectar()
            cursor = conexao.cursor()
            cursor.execute(comandoSQL, valoresFiltro)
            registrosAfetados = cursor.rowcount
            conexao.commit()
            cursor.close()
            conexao.close()

            resultado = True
            mensagem = f"Foram incluidos {registrosAfetados} registros"
        except Exception as e:
            resultado = False
            mensagem = f"Erro ao incluir um nov usuário"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Usuário inválido"
        print(f"{mensagem}")
        
    return resultado, mensagem

# alterar um registro existente
def usuario_alterar_existente(usuario):
    resultado = False
    if isinstance(usuario, Usuario):
        #montando o comando sql 
        builder = Usuario.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.update_sql_and_values(usuario)

        try:    
            conexao = conectar()
            cursor = conexao.cursor()
            cursor.execute(comandoSQL, valoresFiltro)
            registrosAfetados = cursor.rowcount
            conexao.commit()
            cursor.close()
            conexao.close()

            resultado = True
            mensagem = f"Foram alterados {registrosAfetados} registros"
        except Exception as e:
            resultado = False
            mensagem = f"Erro na atualização do usuário"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Usuário inválido"
        print(f"{mensagem}")
        
    return resultado, mensagem

# excluir um registro existente
def usuario_excluir_existente(id):
    builder = Usuario.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.delete_sql_and_values(Usuario(id, None, None, None))

    resultado = False
    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        registrosAfetados = cursor.rowcount
        conexao.commit()
        cursor.close()
        conexao.close()

        resultado = True
        mensagem = f"Foram excluidos {registrosAfetados} registros"
    except Exception as e:
        resultado = False
        mensagem = f"Erro ao excluir o usuário {id}#"
        print(f"{mensagem}")
        
    return resultado, mensagem


# login de acesso (busca pelo email mas confere na rota)
def usuario_login(email):
    try:
        #montando o comando sql 
        builder = Usuario.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.select_sql_and_values({"email": email})

        conexao = conectar()
        if not conexao:
            return None, "Erro na conexão com o banco de dados"
            
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        dados = cursor.fetchone()
        registrosAfetados = cursor.rowcount

        # pegando os dados do banco e convertendo para objeto
        if dados:
            resultado = Usuario.from_db(dados)
        else:
            resultado = None

        cursor.close()
        conexao.close()
        mensagem = f"Foram encontrados {registrosAfetados} registros"
        return resultado, mensagem
        
    except Exception as e:
        # CORREÇÃO: Sempre definir mensagem antes de usar
        mensagem = f"Erro ao localizar o usuário pelo email {email}"
        print(f"{mensagem} ({e})")
        return None, mensagem