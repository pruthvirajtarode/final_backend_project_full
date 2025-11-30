from django.contrib import admin
from .models import Category, Entity, Comment
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id','name')

@admin.register(Entity)
class EntityAdmin(admin.ModelAdmin):
    list_display = ('id','name','category','is_active','created_at')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id','entity','author','created_at')
