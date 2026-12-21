
def montar_prompt_guia(arquivos):

    
    instrucoes = """
    Você é um desenvolvedor especializado em APIs REST.

    Sua tarefa é criar um GUIA RÁPIDO DE UTILIZAÇÃO da API
    com base exclusivamente nos arquivos fornecidos.

    O objetivo é permitir que outro desenvolvedor entenda
    rapidamente como acessar e utilizar a aplicação.

    Organize o guia nas seguintes seções:

    ## 1. Visão geral
    Explique brevemente a finalidade e as principais
    funcionalidades da aplicação.

    ## 2. Acesso e autenticação
    Informe:
    - Endereço base, se identificado.
    - Tipo de autenticação.
    - Como enviar o token.
    - Como obter o token, se identificado.
    - Quais rotas exigem autenticação e quais não exigem.

    ## 3. Endpoints
    Organize os endpoints por funcionalidade.

    Para cada endpoint, utilize EXATAMENTE este formato:

    ### Nome da funcionalidade

    - MÉTODO `/caminho/da/rota`
    - Função: explique o que faz.
    - Parâmetros: informe os parâmetros necessários.
    - Autenticação: informe se exige JWT ou não.

    REGRAS PARA OS ENDPOINTS:
    - Não utilize tabelas.
    - Não crie tabelas vazias.
    - Não repita cabeçalhos.
    - Cada endpoint deve ocupar apenas um bloco de lista.
    - Não omita endpoints identificados nos arquivos.
    - Utilize os caminhos e métodos HTTP reais.

    ## 4. Exemplos de utilização
    Apresente exemplos curtos das principais operações.

    REGRAS PARA OS EXEMPLOS:
    - Utilize somente blocos de código JSON.
    - Todo JSON deve ser válido e completo.
    - Todas as chaves devem possuir aspas duplas.
    - Não utilize comentários dentro do JSON.
    - Nunca escreva "Copy path" ou textos semelhantes.
    - Não invente campos, parâmetros ou respostas.
    - Se não houver informação suficiente para criar
    um exemplo correto, omita o exemplo.
    - Separe requisição e resposta em blocos distintos.
    - Não misture explicações dentro dos blocos JSON.

    ## 5. Avisos importantes

    Divida em:

    ### Problemas confirmados
    Informe problemas identificados diretamente no código,
    explicando quais operações são afetadas e suas consequências.

    ### Riscos potenciais
    Informe configurações ou comportamentos que podem
    representar riscos, mas que não comprovam uma falha
    em todas as situações.

    REGRAS GERAIS:
    - Seja objetivo e evite explicações longas.
    - Limite o guia a aproximadamente 1.500 palavras.
    - Não repita informações.
    - Não transforme o guia em uma auditoria completa.
    - Não invente rotas, parâmetros, URLs ou respostas.
    - Utilize os nomes reais dos campos e funções.
    - Preserve todos os endpoints e problemas de segurança
    confirmados.
    - Se uma informação não estiver disponível, informe isso.
    - Priorize a leitura rápida por desenvolvedores.

    O resultado deve ser um guia prático, organizado
    e consideravelmente mais curto que uma documentação técnica.
    """


    conteudos = ""

    for arquivo in arquivos:
        conteudos += f"""
ARQUIVO: {arquivo["caminho"]}

{arquivo.get("conteudo", "")}

----------------------------------------
"""

    prompt = f"""
{instrucoes}

ARQUIVOS DO PROJETO:

{conteudos}
"""

    return prompt
