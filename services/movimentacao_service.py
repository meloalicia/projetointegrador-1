from datetime import datetime
from models.movimentacao import Movimentacao
from conn import conectar

# listar todos os registros
def movimentacao_listar_todos():
    #montando o comando SQL 
    builder = Movimentacao.get_SQLBuilder()
    comandoSQL = builder.build_select()

    resultado = []
    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = [Movimentacao.from_db(item).to_dict() for item in dados]
        else:
            resultado = []

        cursor.close()
        conexao.close()  
        mensagem = f"Foram encontrados {registrosAfetados} registros"
    except Exception as e:
        mensagem = f"Erro ao localizar as movimentações de produtos"
        print(f"{mensagem} ({e})")
    
    return resultado, mensagem

# listar apenas um registro filtrado pela PK
def movimentacao_lista_selecionado(id):
    #montando o comando sql 
    builder = Movimentacao.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.select_sql_and_values({"id": id})

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        dados = cursor.fetchone()
        registrosAfetados = cursor.rowcount

        # pegando os dados do banco e convertendo para objeto
        if dados:
            resultado = Movimentacao.from_db(dados).to_dict()
        else:
            resultado = None

        cursor.close()
        conexao.close()
        mensagem = f"Foram encontrados {registrosAfetados} registros"
        return resultado, mensagem
    except Exception as e:
        print(f"Erro ao localizar a movimentação de produto {id}# {e}")
        print(f"{mensagem} ({e})")
        return None, mensagem

# salva um novo registro
def movimentacao_salvar_novo(movimentacao):
    resultado = False
    if isinstance(movimentacao, Movimentacao):
        #montando o comando sql 
        builder = Movimentacao.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.insert_sql_and_values(movimentacao)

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
            mensagem = f"Erro ao incluir uma movimentação de produto"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Movimentação inválida"
        print(f"{mensagem}")
        
    return resultado, mensagem

# alterar um registro existente
def movimentacao_alterar_existente(movimentacao):
    resultado = False
    if isinstance(movimentacao, Movimentacao):
        #montando o comando sql 
        builder = Movimentacao.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.update_sql_and_values(movimentacao)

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
            mensagem = f"Erro na atualização da movimentação de produto"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Movimentação inválida"
        print(f"{mensagem}")
        
    return resultado, mensagem

# excluir um registro existente
def movimentacao_excluir_existente(id):
    builder = Movimentacao.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.delete_sql_and_values(Movimentacao(id, None, None, None, None, None, None, None))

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
        mensagem = f"Erro ao excluir a Movimentação de produto {id}#"
        print(f"{mensagem}")
        
    return resultado, mensagem


# listar todos os registros
def movimentacao_listar_filtros(criterios, valores):
    #montando o comando SQL 
    comandoSQL = "SELECT IDPRODUTO, IDCATEGORIA, IDLOTE, IDMOVIMENTACAO, DATA_MOVIMENTOCAO, TIPO, IDFORNECEDOR, IDUSUARIO FROM VW_EXTRATO"
    filtroSQL = " AND ".join([c for c in criterios])
    comandoSQL += " WHERE " + filtroSQL

    resultado = []
    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valores)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = []
            for item in dados:
                dataMovimentacao_formatada = datetime.strftime(item[4], "%Y-%m-%d")
                estoque = {"idproduto":item[0],
                           "idcategoria":item[1],
                           "idlote":item[2],
                           "idmovimento":item[3],
                           "dataMovimentacao":dataMovimentacao_formatada,
                           "tipo":item[5],
                           "idfornecedor":item[6],
                           "idusuario":item[7],
                        }
                resultado.append(estoque)     
        else:
            resultado = []

        cursor.close()
        conexao.close()  
        mensagem = f"Foram encontrados {registrosAfetados} registros"
    except Exception as e:
        mensagem = f"Erro ao localizar as movimentações de produtos"
        print(f"{mensagem} ({e})")
    
    return resultado, mensagem
