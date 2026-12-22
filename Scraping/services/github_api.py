import requests
from Scraping.config import HEADERS

def verificar_repositorio(path):
    response = requests.get(path, headers=HEADERS)
    
    if response.status_code != 200:
        return False
    
    return True






def fazer_get(path):

    response = requests.get(
        path,
        headers=HEADERS
    )
    response.raise_for_status()

    return response.json()


def acessar_arquivo(url):

    response = requests.get(
        url,
        headers=HEADERS
    )

    response.raise_for_status()

    return response.text