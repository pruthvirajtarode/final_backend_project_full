from django.test import TestCase
from .models import Category, Entity

class SimpleModelTest(TestCase):
    def test_create_entity(self):
        c = Category.objects.create(name='Cat1')
        e = Entity.objects.create(name='E1', category=c)
        self.assertEqual(Entity.objects.count(), 1)
        self.assertEqual(e.category.name, 'Cat1')
