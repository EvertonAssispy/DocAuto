from django.urls import path
from .Views.repository import ExplorarRepositorioView
from .Views.selection import SelecionarArquivosView


urlpatterns = [
    path("explorar/", ExplorarRepositorioView.as_view(), name="explorar-repositorio"),
    path("selecionar/", SelecionarArquivosView.as_view(), name="selecionar-arquivos"),
]