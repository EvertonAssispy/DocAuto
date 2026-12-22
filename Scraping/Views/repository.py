
from urllib.parse import urlparse

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

import uuid
from django.core.cache import cache
from ..serializers import SelecaoArquivosSerializer
from ..services.file_selector import seletor

from ..serializers import RepositorioSerializer
from ..services.explorer import explorar
from ..services.github_api import verificar_repositorio
from ..services.prompt_selector import montar_prompt_selecao

class ExplorarRepositorioView(APIView):

    def post(self, request):

        serializer = RepositorioSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        url = serializer.validated_data["url"]

        partes = urlparse(url).path.strip("/").split("/")

        if urlparse(url).netloc not in ["github.com", "www.github.com"] or len(partes) != 2:
            return Response(
                {"erro": "Informe uma URL válida de um repositório GitHub."},
                status=status.HTTP_400_BAD_REQUEST
            )


        usuario, repositorio = partes
                
        url = f"https://api.github.com/repos/{usuario}/{repositorio}"
        
        print(url)

 
        if verificar_repositorio(url):
    
        
            api_url = f"https://api.github.com/repos/{usuario}/{repositorio}/contents/"

            arquivos = explorar(api_url)

            processamento_id = str(uuid.uuid4())

            cache.set(
                processamento_id,
                arquivos,
                timeout=3600
            )

            prompt_selecao = montar_prompt_selecao(arquivos)
        else:
            return Response(
                {"erro": "Informe uma URL válida de um repositório GitHub."}, status=status.HTTP_400_BAD_REQUEST)     

        return Response({
            "processamento_id": processamento_id,
            "total": len(arquivos),
            "arquivos": arquivos,
            "prompt_selecao": prompt_selecao
        })
