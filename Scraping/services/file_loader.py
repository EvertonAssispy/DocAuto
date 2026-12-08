from .github_api import acessar_arquivo



def loader(arquivos_selecionados):
    
    lista_pronta = []
    
    for i in arquivos_selecionados:
    
        arquivo_selecionado = acessar_arquivo(i["download_url"])
        
        nova_lista = {
            "nome": i["nome"],
            "caminho": i["caminho"],
            "conteudo": arquivo_selecionado
        }
        
        lista_pronta.append(nova_lista)
    
    
    return lista_pronta()
    