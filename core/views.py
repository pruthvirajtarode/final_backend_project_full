from rest_framework import viewsets, mixins, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from django.db.models import Count
from .models import Category, Entity, Comment
from .serializers import CategorySerializer, EntitySerializer, CommentSerializer
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name']

class EntityViewSet(viewsets.ModelViewSet):
    queryset = Entity.objects.select_related('category').prefetch_related('comments').all()
    serializer_class = EntitySerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['is_active','category']
    search_fields = ['name','description']
    ordering_fields = ['created_at','name']

    @action(detail=False, methods=['get'])
    def stats(self, request):
        total = Entity.objects.count()
        active = Entity.objects.filter(is_active=True).count()
        per_category = Entity.objects.values('category__name').annotate(count=Count('id')).order_by('-count')
        return Response({'total': total, 'active': active, 'per_category': list(per_category) })

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.select_related('entity').all()
    serializer_class = CommentSerializer
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['author','text']
