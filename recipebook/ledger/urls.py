from django.urls import path

from .views import index
from .views import recipes
from .views import recipe1
from .views import recipe2

urlpatterns = [
    path('', index, name='index'),
    path('recipes/list/', recipes, name="recipes-list"),
    path('recipe/1/', recipe1, name="recipes-1"),
    path('recipe/2/', recipe2, name="recipes-2"),
]

app_name = "ledger" 