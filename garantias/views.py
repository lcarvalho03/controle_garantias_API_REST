"""ViewSets responsáveis pelos endpoints da API de categorias e produtos."""

#from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Categoria, Produto
from .serializers import CategoriaSerializer, ProdutoSerializer


class CategoriaViewSet(viewsets.ModelViewSet):
    """CRUD de categorias. Compartilhadas entre todos os usuários (não é dado sensível)."""
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [permissions.IsAuthenticated]


class ProdutoViewSet(viewsets.ModelViewSet):
    """CRUD de produtos. Cada usuário só enxerga e manipula os seus próprios produtos."""
    serializer_class = ProdutoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """Restringe a consulta apenas aos produtos do usuário autenticado."""
        return Produto.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        """Associa automaticamente o produto criado ao usuário autenticado."""
        serializer.save(usuario=self.request.user)
