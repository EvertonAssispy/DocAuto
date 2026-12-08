def seletor(arquivos_encontrados, selecionados):

    lista_vazia = []

    i = 0

    while i < len(arquivos_encontrados):

        arquivo = arquivos_encontrados[i]

        if arquivo["caminho"] in selecionados:
           
            lista_vazia.append(arquivo)
    
        i+=1

    return lista_vazia