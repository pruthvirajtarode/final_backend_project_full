from rest_framework import serializers
from .models import Category, Entity, Comment

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','name','description']

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id','entity','author','text','created_at']
        read_only_fields = ['created_at']

class EntitySerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all(), allow_null=True, required=False)

    class Meta:
        model = Entity
        fields = ['id','name','description','category','is_active','created_at','updated_at','comments']
        read_only_fields = ['created_at','updated_at']
