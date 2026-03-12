from django.urls import path
from .views import recipe_list, recipe_detail, add_recipes, add_images

urlpatterns = [
    path('recipes/list/', recipe_list, name="recipes-list"),
    path('recipe/<int:id>/', recipe_detail, name="recipe-detail"),
    path('recipe/add/', add_recipes, name="add-recipes"),
    path('recipe/<int:pk>/add_image/', add_images, name="add-image")
]

app_name = "ledger" 