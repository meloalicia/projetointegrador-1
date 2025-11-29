from datetime import datetime
from models.produto import Produto
from conn import conectar

# listar todos os registros
def produto_listar_todos():
    #montando o comando SQL 
    builder = Produto.get_SQLBuilder()
    comandoSQL = builder.build_select()

    resultado = []
    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = [Produto.from_db(item).to_dict() for item in dados]
        else:
            resultado = []

        cursor.close()
        conexao.close()  
        mensagem = f"Foram encontrados {registrosAfetados} registros"
    except Exception as e:
        mensagem = f"Erro ao localizar os produtos"
        print(f"{mensagem} ({e})")
    
    return resultado, mensagem

# listar apenas um registro filtrado pela PK
def produto_lista_selecionado(id):
    #montando o comando sql 
    builder = Produto.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.select_sql_and_values({"id": id})

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        dados = cursor.fetchone()
        registrosAfetados = cursor.rowcount

        # pegando os dados do banco e convertendo para objeto
        if dados:
            resultado = Produto.from_db(dados).to_dict()
        else:
            resultado = None

        cursor.close()
        conexao.close()
        mensagem = f"Foram encontrados {registrosAfetados} registros"
        return resultado, mensagem
    except Exception as e:
        print(f"Erro ao localizar o produto {id}# {e}")
        print(f"{mensagem} ({e})")
        return None, mensagem

# salva um novo registro
def produto_salvar_novo(produto):
    resultado = False
    if isinstance(produto, Produto):
        #montando o comando sql 
        builder = Produto.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.insert_sql_and_values(produto)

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
            mensagem = f"Erro ao incluir um novo produto"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Produto inválido"
        print(f"{mensagem}")
        
    return resultado, mensagem

# alterar um registro existente
def produto_alterar_existente(produto):
    resultado = False
    if isinstance(produto, Produto):
        #montando o comando sql 
        builder = Produto.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.update_sql_and_values(produto)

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
            mensagem = f"Erro na atualização do produto"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Produto inválido"
        print(f"{mensagem}")
        
    return resultado, mensagem

# excluir um registro existente
def produto_excluir_existente(id):
    builder = Produto.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.delete_sql_and_values(Produto(id, None, None, None, None, None))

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
        mensagem = f"Erro ao excluir o produto {id}#"
        print(f"{mensagem}")
        
    return resultado, mensagem


# listar registros filtrado 
def produto_lista_categoria(idcategoria):
    #montando o comando sql 
    builder = Produto.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.select_sql_and_values({"idcategoria": idcategoria})

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = [Produto.from_db(item).to_dict() for item in dados]
        else:
            resultado = None

        cursor.close()
        conexao.close()
        mensagem = f"Foram encontrados {registrosAfetados} registros"
        return resultado, mensagem
    except Exception as e:
        print(f"Erro ao localizar o produto {id}# {e}")
        print(f"{mensagem} ({e})")
        return None, mensagem

# listar registros filtrado 
def produto_lista_alerta_estoque():
    #montando o comando sql 
    comandoSQL = "SELECT IDPRODUTO, ESTOQUE_MINIMO, ESTOQUE, ALERTA_ESTOQUE, IDLOTE FROM VW_ESTOQUE"

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = []
            for item in dados:
                estoque = {"idproduto":item[0],
                           "minimo":item[1],
                           "estoque":item[2],
                           "alerta":item[3],
                           "idlote":item[4],
                        }
                resultado.append(estoque)                
        else:
            resultado = None

        cursor.close()
        conexao.close()
        mensagem = f"Foram encontrados {registrosAfetados} registros"
        return resultado, mensagem
    except Exception as e:
        print(f"Erro ao localizar o alerta de produtos {e}")
        print(f"{mensagem} ({e})")
        return None, mensagem

# listar registros filtrado 
def produto_lista_alerta_validade():
    #montando o comando sql 
    comandoSQL = "SELECT IDPRODUTO, IDLOTE, DATA_VALIDADE, DIAS_RESTANTES, ESTOQUE, ALERTA_VALIDADE FROM VW_VALIDADE"

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = []
            for item in dados:
                dataValidade_formatada = datetime.strftime(item[2], "%Y-%m-%d")
                estoque = {"idproduto":item[0],
                           "idlote":item[1],
                           "dataValidade":dataValidade_formatada,
                           "diasRestantes":item[3],
                           "estoque":item[4],
                           "alerta":item[5],
                        }
                resultado.append(estoque)                
        else:
            resultado = None

        cursor.close()
        conexao.close()
        mensagem = f"Foram encontrados {registrosAfetados} registros"
        return resultado, mensagem
    except Exception as e:
        print(f"Erro ao localizar o alerta de produtos {e}")
        print(f"{mensagem} ({e})")
        return None, mensagem