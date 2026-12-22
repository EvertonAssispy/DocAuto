from rest_framework import serializers


class RepositorioSerializer(serializers.Serializer):
    url = serializers.URLField()
    
    
    
    
class SelecaoArquivosSerializer(serializers.Serializer):
    processamento_id = serializers.UUIDField()
    selecionados = serializers.ListField(
        child=serializers.CharField()
    )