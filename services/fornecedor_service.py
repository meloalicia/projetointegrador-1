from models.fornecedor import Fornecedor
from conn import conectar


# listar todos os registros
def fornecedor_listar_todos():
    #montando o comando SQL 
    builder = Fornecedor.get_SQLBuilder()
    comandoSQL = builder.build_select()

    resultado = []
    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = [Fornecedor.from_db(item).to_dict() for item in dados]
        else:
            resultado = []

        cursor.close()
        conexao.close()  
        mensagem = f"Foram encontrados {registrosAfetados} registros"
    except Exception as e:
        mensagem = f"Erro ao localizar os fornecedores"
        print(f"{mensagem} ({e})")
    
    return resultado, mensagem

# listar apenas um registro filtrado pela PK
def fornecedor_lista_selecionado(id):
    #montando o comando sql 
    builder = Fornecedor.get_SQLBuilder()    
    comandoSQL, valoresFiltro = builder.select_sql_and_values({"id": id})

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        dados = cursor.fetchone()
        registrosAfetados = cursor.rowcount

        # pegando os dados do banco e convertendo para objeto
        if dados:
            resultado = Fornecedor.from_db(dados).to_dict()
        else:
            resultado = None

        cursor.close()
        conexao.close()
        mensagem = f"Foram encontrados {registrosAfetados} registros"
        return resultado, mensagem
    except Exception as e:
        mensagem = f"Erro ao localizar o fornecedor {id}#"
        print(f"{mensagem} ({e})")
        return None, mensagem

# salva um novo registro
def fornecedor_salvar_novo(fornecedor):

    resultado = False
    if isinstance(fornecedor, Fornecedor):
        #montando o comando sql 
        builder = Fornecedor.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.insert_sql_and_values(fornecedor)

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
            mensagem = f"Erro ao incluir um novo fornecedor"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Fornecedor inválido"
        print(f"{mensagem}")
        
    return resultado, mensagem

# alterar um registro existente
def fornecedor_alterar_existente(fornecedor):
    resultado = False
    if isinstance(fornecedor, Fornecedor):
        #montando o comando sql 
        builder = Fornecedor.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.update_sql_and_values(fornecedor)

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
            mensagem = f"Erro na atualização do fornecedor"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Fornecedor inválido"
        print(f"{mensagem}")
        
    return resultado, mensagem

# excluir um registro existente
def fornecedor_excluir_existente(id):
    builder = Fornecedor.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.delete_sql_and_values(Fornecedor(id, None, None, None))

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
        mensagem = f"Erro ao excluir o fornecedor {id}#"
        print(f"{mensagem} ({e})")
        
    return resultado, mensagem
