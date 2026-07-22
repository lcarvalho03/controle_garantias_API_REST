"""Configuração do Django Admin para gerenciar categorias e produtos visualmente."""

from django.contrib import admin
from .models import Categoria, Produto


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome']
    search_fields = ['nome']


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'usuario', 'categoria', 'data_compra', 'data_vencimento_garantia_display']
    list_filter = ['categoria', 'data_compra']
    search_fields = ['nome', 'marca', 'usuario__username']

    @admin.display(description='Vencimento da Garantia')
    def data_vencimento_garantia_display(self, obj: Produto):
        return obj.data_vencimento_garantia
