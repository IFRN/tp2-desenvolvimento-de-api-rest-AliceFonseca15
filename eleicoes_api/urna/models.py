from django.db import models
from django.db.models import PROTECT,CASCADE
from django.core.exceptions import ValidationError

class Eleitor(models.Model):
    nome = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    cpf = models.CharField(max_length=14, unique=True,help_text='Formato: 000.000.000-00')
    data_nascimento = models.DateField()
    ativo = models.BooleanField(default=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Eleitor'
        verbose_name_plural = 'Eleitores'

    def __str__(self):
        return f'{self.nome}'
class Eleicao(models.Model):
    TIPO_CHOICES = [
        ('ESTUDANTIL','Estudantil'),
        ('SINDICAL','Sindical'),
        ('ASSOCIACAO','Associação'),
        ('CONDOMINIO','Condominio'),
        ('CONSELHO','Conselho'),
        ('OUTRA','Outra')
    ]
    STATUS_CHOICES = [
        ('RASCUNHO','Rascunho'),
        ('ABERTA','Aberta'),
        ('ENCERRADA','Encerrada'),
        ('APURADA','Apurada'),
        ('CONSELHO','Conselho'),
        ('OUTRA','Outra')
    ]

    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    tipo = models.CharField(max_length=20,choices = TIPO_CHOICES)
    data_inicio = models.DateTimeField()
    data_fim = models.DateTimeField()
    status = models.CharField(max_length=20,choices = STATUS_CHOICES,default = 'RASCUNHO')
    permite_branco = models.BooleanField(default=True)
    criada_por = models.ForeignKey(Eleitor, on_delete=PROTECT,related_name='eleicoes_criadas')

    class Meta:
        verbose_name = 'Eleicao'
        verbose_name_plural = 'Eleicoes'

    def clean(self):
        erros = {}
        if self.data_fim <= self.data_inicio:
            erros[self.data_fim] = 'data_fim não pode ser maior que data_inicio'
        
        if erros:
            raise ValidationError(erros)

    def __str__(self):
        return f'{self.titulo}'

class Candidato(models.Model):
    eleicao = models.ForeignKey(Eleicao, on_delete=CASCADE,related_name='candidatos')
    numero = models.PositiveIntegerField()
    nome = models.CharField(max_length=150)
    nome_urna = models.CharField(max_length=50)
    partido_ou_chapa = models.CharField(max_length=100,blank = True)
    proposta = models.TextField(blank=True)
    foto_url = models.URLField(blank=True)

    class Meta:
        verbose_name = 'Canditado'
        verbose_name_plural = 'Candidatos'

    def __str__(self):
        return f'{self.nome}'

class AptidaoEleitor(models.Model):
    eleitor = models.ForeignKey(Eleitor, on_delete=PROTECT,related_name='aptidoes')
    eleicao = models.ForeignKey(Eleicao, on_delete=CASCADE,related_name='aptos')
    data_inclusao = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'AptidaoEleitor'
        verbose_name_plural = 'AptidaoEleitores'
        unique_together = [('eleitor', 'eleicao')]

    def __str__(self):
        return f'{self.eleitor.nome} - {self.eleicao.titulo}'

class RegistroVotacao(models.Model):
    eleitor = models.ForeignKey(Eleitor, on_delete=PROTECT,related_name='registros_votacao')
    eleicao = models.ForeignKey(Eleicao, on_delete=PROTECT,related_name='registros_votacao')
    data_hora = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'RegistroVotacao'
        verbose_name_plural = 'RegistrosVotacao'
        unique_together = [('eleitor', 'eleicao')]

    def __str__(self):
        return f'{self.eleitor.nome} - {self.eleicao.titulo}'
class Voto(models.Model):
    candidato = models.ForeignKey(Candidato, on_delete=PROTECT,related_name='votos', null=True, blank=True)
    em_branco = models.BooleanField(default=False)
    data_hora = models.DateTimeField(auto_now_add=True)
    comprovante_hash = models.CharField(max_length=64, unique=True)

    class Meta:
        verbose_name = 'Voto'
        verbose_name_plural = 'Votos'

    def clean(self):
        erros = {}
        if self.em_branco == True and self.candidato != None:
            erros['votacao'] = 'em_branco=True E candidato=None) OU(em_branco=False E candidato is not None) são obrigatórios'
        if erros:
            raise ValidationError(erros)

    def __str__(self):
        return f'{self.Canditado.nome} - {self.data_hora}'


