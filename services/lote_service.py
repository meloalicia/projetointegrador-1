from models.lote import Lote
from conn import conectar

# listar todos os registros
def lote_listar_todos():
    #montando o comando SQL 
    builder = Lote.get_SQLBuilder()
    comandoSQL = builder.build_select()

    resultado = []
    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = [Lote.from_db(item).to_dict() for item in dados]
        else:
            resultado = []

        cursor.close()
        conexao.close()  
        mensagem = f"Foram encontrados {registrosAfetados} registros"
    except Exception as e:
        mensagem = f"Erro ao localizar os lotes de produtos"
        print(f"{mensagem} ({e})")
    
    return resultado, mensagem

# listar apenas um registro filtrado pela PK
def lote_lista_selecionado(id):
    #montando o comando sql 
    builder = Lote.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.select_sql_and_values({"id": id})

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        dados = cursor.fetchone()
        registrosAfetados = cursor.rowcount

        # pegando os dados do banco e convertendo para objeto
        if dados:
            resultado = Lote.from_db(dados).to_dict()
        else:
            resultado = None

        cursor.close()
        conexao.close()
        mensagem = f"Foram encontrados {registrosAfetados} registros"
        return resultado, mensagem
    except Exception as e:
        print(f"Erro ao localizar o lote de produto {id}# {e}")
        print(f"{mensagem} ({e})")
        return None, mensagem

# salva um novo registro
def lote_salvar_novo(lote):
    resultado = False
    if isinstance(lote, Lote):
        #montando o comando sql 
        builder = Lote.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.insert_sql_and_values(lote)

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
            mensagem = f"Erro ao incluir um novo lote de produto"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Lote inválido"
        print(f"{mensagem}")
        
    return resultado, mensagem

# alterar um registro existente
def lote_alterar_existente(lote):
    resultado = False
    if isinstance(lote, Lote):
        #montando o comando sql 
        builder = Lote.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.update_sql_and_values(lote)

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
            mensagem = f"Erro na atualização do lote de produto"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Lote inválido"
        print(f"{mensagem}")
        
    return resultado, mensagem

# excluir um registro existente
def lote_excluir_existente(id):
    builder = Lote.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.delete_sql_and_values(Lote(id, None, None, None, None, None, None))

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
        mensagem = f"Erro ao excluir o lote de produto {id}#"
        print(f"{mensagem}")
        
    return resultado, mensagem


# listar registros por filtro
def lote_lista_por_numero_lote(numero):
    #montando o comando sql 
    builder = Lote.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.select_sql_and_values({"numero": numero})

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = [Lote.from_db(item).to_dict() for item in dados]
        else:
            resultado = []

        cursor.close()
        conexao.close()  
        mensagem = f"Foram encontrados {registrosAfetados} registros"
    except Exception as e:
        mensagem = f"Erro ao localizar os lotes de produtos"
        print(f"{mensagem} ({e})")
    
    return resultado, mensagem

# listar registros por filtro
def lote_lista_por_produto(idproduto):
    #montando o comando sql 
    builder = Lote.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.select_sql_and_values({"idproduto": idproduto})

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = [Lote.from_db(item).to_dict() for item in dados]
        else:
            resultado = []

        cursor.close()
        conexao.close()  
        mensagem = f"Foram encontrados {registrosAfetados} registros"
    except Exception as e:
        mensagem = f"Erro ao localizar os lotes de produtos"
        print(f"{mensagem} ({e})")
    
    return resultado, mensagem

# listar registros por filtro
def lote_lista_por_fornecedor(idfornecedor):
    #montando o comando sql 
    builder = Lote.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.select_sql_and_values({"idfornecedor": idfornecedor})

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = [Lote.from_db(item).to_dict() for item in dados]
        else:
            resultado = []

        cursor.close()
        conexao.close()  
        mensagem = f"Foram encontrados {registrosAfetados} registros"
    except Exception as e:
        mensagem = f"Erro ao localizar os lotes de produtos"
        print(f"{mensagem} ({e})")
    
    return resultado, mensagem

# listar registros por filtro
def lote_lista_por_validade(dataValidade_inicial, dataValidade_final):
    #montando o comando sql 
    builder = Lote.get_SQLBuilder()
    
    #montando a consulta base de select sem where
    comandoSQL = builder.build_select(None)
    comandoSQL += " WHERE DATA_VALIDADE >= %s AND DATA_VALIDADE <= %s"    

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, (dataValidade_inicial, dataValidade_final))
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = [Lote.from_db(item).to_dict() for item in dados]
        else:
            resultado = []

        cursor.close()
        conexao.close()  
        mensagem = f"Foram encontrados {registrosAfetados} registros"
    except Exception as e:
        mensagem = f"Erro ao localizar os lotes de produtos"
        print(f"{mensagem} ({e})")
    
    return resultado, mensagem