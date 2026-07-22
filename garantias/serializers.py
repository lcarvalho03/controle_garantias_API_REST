"""Módulo de serializadores do Django REST Framework.

Converte e valida dados entre requisições/respostas HTTP (JSON) e as
instâncias dos modelos de banco de dados Categoria e Produto.
"""

from rest_framework import serializers
from .models import Categoria, Produto


class CategoriaSerializer(serializers.ModelSerializer):
    """Serializador para a entidade Categoria.

    Mapeia os campos do modelo Categoria para representações JSON,
    permitindo a criação e consulta das categorias de produtos.
    """

    class Meta:
        """Configurações do serializador Categoria.

        Define o modelo associado e a lista de campos que serão
        expostos na API.
        """

        model = Categoria
        fields = ['id', 'nome']


class ProdutoSerializer(serializers.ModelSerializer):
    """Serializador para a entidade Produto.

    Responsável pela validação e conversão dos dados do produto.
    Expõe os dados cadastrais básicos, campos calculados de garantia e
    a leitura aninhada do nome da categoria associada.
    """

    # Campos calculados (somente leitura), expostos na resposta da API
    data_vencimento_garantia = serializers.ReadOnlyField()
    garantia_vigente = serializers.ReadOnlyField()

    # Mostra o nome da categoria na leitura, mas aceita apenas o ID na escrita
    categoria_nome = serializers.CharField(source='categoria.nome', read_only=True)

    class Meta:
        """Configurações avançadas do serializador Produto.

        Atribui o modelo base, mapeia a lista completa de atributos
        expostos e estabelece quais campos possuem restrição de alteração.
        """

        model = Produto
        fields = [
            'id',
            'nome',
            'marca',
            'loja',
            'valor',
            'categoria',
            'categoria_nome',
            'data_compra',
            'prazo_garantia_meses',
            'data_vencimento_garantia',
            'garantia_vigente',
            'observacoes',
            'criado_em',
            'atualizado_em',
        ]
        read_only_fields = ['criado_em', 'atualizado_em']
