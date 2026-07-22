"""Modelos de dados do app de controle de garantias."""
from dateutil.relativedelta import relativedelta
from django.conf import settings
from django.db import models


class Categoria(models.Model):
    """Categoria de um produto (ex: Eletrônico, Eletrodoméstico, Móvel)."""
    nome = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = 'Categorias'
        ordering = ['nome']

    def __str__(self) -> str:
        return f'{self.nome}'


class Produto(models.Model):
    """Um produto cadastrado pelo usuário, com os dados da garantia."""
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='produtos',
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='produtos',
    )
    nome = models.CharField(max_length=200)
    marca = models.CharField(max_length=100, blank=True)
    loja = models.CharField(max_length=150, blank=True)
    valor = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    data_compra = models.DateField()
    prazo_garantia_meses = models.PositiveIntegerField(
        help_text='Duração da garantia em meses (ex: 12 para 1 ano).'
    )
    observacoes = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-data_compra']

    def __str__(self) -> str:
        return f'{self.nome} ({self.usuario})'

    @property
    def data_vencimento_garantia(self):
        """Calcula a data em que a garantia vence, a partir da data da compra e do prazo."""
        return self.data_compra + relativedelta(months=self.prazo_garantia_meses)

    @property
    def garantia_vigente(self) -> bool:
        """Indica se a garantia ainda está dentro do prazo (comparado a hoje)."""
        from django.utils import timezone
        return self.data_vencimento_garantia >= timezone.now().date()
