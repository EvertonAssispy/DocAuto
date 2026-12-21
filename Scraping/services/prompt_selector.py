


def montar_prompt_selecao(arquivos):

    instrucoes = """
    Você é um engenheiro de software especializado em análise
    de código-fonte.

    Sua tarefa é analisar a estrutura de um repositório e
    selecionar os arquivos necessários para produzir uma
    documentação técnica completa.

    Selecione somente os arquivos relevantes para compreender
    a arquitetura, tecnologias, modelos, endpoints, regras de
    negócio, autenticação e funcionamento do projeto.

    Evite arquivos desnecessários, como ambientes virtuais,
    arquivos compilados, caches e testes que não sejam relevantes.

    Retorne somente os caminhos dos arquivos selecionados,
    em formato JSON, sem explicações adicionais.
    
    FORMATO DE RETORNO:

    Retorne exclusivamente um objeto JSON válido, sem Markdown,
    sem blocos de código e sem explicações adicionais.

    O objeto deve possuir a chave "selecionados",
    contendo uma lista de strings com os caminhos completos
    dos arquivos escolhidos.

    REGRAS DO RETORNO:

    - Utilize exatamente os caminhos fornecidos na lista.
    - Não invente ou modifique caminhos.
    - Não inclua arquivos que não estejam na lista disponível.
    - Não repita caminhos.
    - Selecione todos os arquivos necessários para uma
    documentação técnica consistente.
    - Evite selecionar arquivos irrelevantes.
    """

    arquivos_disponiveis = ""

    for arquivo in arquivos:
        arquivos_disponiveis += f"""
            Nome: {arquivo["nome"]}
            Caminho: {arquivo["caminho"]}
        """

    prompt = f"""
        {instrucoes}

        ARQUIVOS DISPONÍVEIS:

        {arquivos_disponiveis}
    """

    return prompt