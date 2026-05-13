from rest_framework import serializers
from .models import Eleicao,Eleitor
import re

class EleitorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Eleitor
        fields = '__all__'
    
    def validate_cpf(self, value):

        cpf_regex = r'^\d{3}\.\d{3}\.\d{3}-\d{2}$'
        
        if not re.match(cpf_regex, value):
            raise serializers.ValidationError(
                "O CPF deve estar no formato 000.000.000-00"
            )           
        return value

class EleicaoSerializer(serializer.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    total_candidatos = serializers.SerializerMethodField()

    total_aptos = serializers.SerializerMethodField()

    class Meta:
        model = Eleicao
        fields = [
            'id', 'titulo', 'descricao', 'tipo', 'data_inicio', 
            'data_fim', 'status', 'status_display', 'permite_branco', 
            'criada_por', 'total_candidatos', 'total_aptos'
        ]

    def get_total_candidatos(self, obj):
   
        return obj.candidatos.count()

    def get_total_aptos(self, obj): 
        return obj.aptos.count()

class CandidatoSerializer(serializer.ModelSerializer):
    class Meta:
        model = Candidato
        fields = '__all__'

class AptidaoEleitoresSerializer(serializer.ModelSerializer):
   class Meta:
        model = AptidaoEleitor
        fields = '__all__'

class VotoSerializer(serializer.ModelSerializer):
    class Meta:
        model = Voto
        fields = '__all__'
    




