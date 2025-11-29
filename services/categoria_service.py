from models.categoria import Categoria
from conn import conectar

# listar todos os registros
def categoria_listar_todos():
    #montando o comando SQL 
    builder = Categoria.get_SQLBuilder()
    comandoSQL = builder.build_select()
    
    resultado = []
    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL)
        dados = cursor.fetchall()
        registrosAfetados = cursor.rowcount

        if dados:
            resultado = [Categoria.from_db(item).to_dict() for item in dados]
        else:
            resultado = []

        cursor.close()
        conexao.close()  
        mensagem = f"Foram encontrados {registrosAfetados} registros"
    except Exception as e:
        mensagem = f"Erro ao localizar as categorias"
        print(f"{mensagem} ({e})")
    
    return resultado, mensagem

# listar apenas um registro filtrado pela PK
def categoria_lista_selecionado(id):
    #montando o comando sql 
    builder = Categoria.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.select_sql_and_values({"id": id})

    try:    
        conexao = conectar()
        cursor = conexao.cursor()
        cursor.execute(comandoSQL, valoresFiltro)
        dados = cursor.fetchone()
        registrosAfetados = cursor.rowcount

        # pegando os dados do banco e convertendo para objeto
        if dados:
            resultado = Categoria.from_db(dados).to_dict()
        else:
            resultado = None

        cursor.close()
        conexao.close()
        mensagem = f"Foram encontrados {registrosAfetados} registros"
        return resultado, mensagem
    except Exception as e:
        mensagem = f"Erro ao localizar a categoria {id}#"
        print(f"{mensagem} ({e})")
        return None, mensagem

# salva um novo registro
def categoria_salvar_novo(categoria):
    resultado = False
    if isinstance(categoria, Categoria):
        #montando o comando sql 
        builder = Categoria.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.insert_sql_and_values(categoria)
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
            mensagem = f"Erro ao incluir uma nova categoria"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Categoria inválida"
        print(f"{mensagem} ")
        
    return resultado, mensagem

# alterar um registro existente
def categoria_alterar_existente(categoria):
    resultado = False

    if isinstance(categoria, Categoria):
        #montando o comando sql 
        builder = Categoria.get_SQLBuilder()
        comandoSQL, valoresFiltro = builder.update_sql_and_values(categoria)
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
            mensagem = f"Erro na atualização da categoria"
            print(f"{mensagem} ({e})")
    else:
        resultado = False
        mensagem = f"Categoria inválida"
        print(f"{mensagem} ")
        
    return resultado, mensagem

# excluir um registro existente
def categoria_excluir_existente(id):
    builder = Categoria.get_SQLBuilder()
    comandoSQL, valoresFiltro = builder.delete_sql_and_values(Categoria(id, None))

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
        mensagem = f"Erro ao excluir a categoria {id}#"
        print(f"{mensagem} ({e})")
        
    return resultado, mensagem
