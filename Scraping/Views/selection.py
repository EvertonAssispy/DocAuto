
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.core.cache import cache

from ..serializers import SelecaoArquivosSerializer
from ..services.file_selector import seletor


class SelecionarArquivosView(APIView):

    def post(self, request):

        serializer = SelecaoArquivosSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        processamento_id = str(serializer.validated_data["processamento_id"])
        selecionados = serializer.validated_data["selecionados"]

        arquivos = cache.get(processamento_id)

        if arquivos is None:
            return Response(
                {"erro": "Processamento não encontrado ou expirado."},
                status=status.HTTP_404_NOT_FOUND
            )

        arquivos_selecionados = seletor(arquivos, selecionados)

        return Response({
            "total": len(arquivos_selecionados),
            "arquivos_selecionados": arquivos_selecionados
        })
