from .github_api import fazer_get, acessar_arquivo
from ..filters.filters import IGNORAR


def explorar(path):
    arquivos_encontrados = []

    res = fazer_get(path)

    for item in res:

        if item["name"] in IGNORAR:
            continue

        if item["type"] == "dir":
            resultado = explorar(item["url"])
            arquivos_encontrados.extend(resultado)

        elif item["type"] == "file":
            # conteudo = acessar_arquivo(item["download_url"])

            arquivos_encontrados.append({
                        "nome": item["name"],
                        "caminho": item["path"],
                        "download_url": item["download_url"]
                    })

    return arquivos_encontrados