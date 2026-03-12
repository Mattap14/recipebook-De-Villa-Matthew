from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User
from useraccounts.models import Profile 

class Ingredient(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return(self.name)
    
class Recipe(models.Model):
    name = models.CharField(max_length=100)
    created_on = models.DateTimeField(auto_now_add=True, null=True)
    updated_on = models.DateTimeField(auto_now=True, null=True)

    author = models.ForeignKey(
        Profile, 
        on_delete=models.CASCADE,
        related_name='recipes',
        null = True
    )

    def __str__(self):
        return(self.name)
    
    def get_absolute_url(self):
        return reverse('ledger:recipe-detail', args=[str(self.id)])

class RecipeIngredient(models.Model):
    quantity = models.CharField(max_length=100)
    ingredient = models.ForeignKey(
        Ingredient, 
        on_delete=models.CASCADE,
        related_name='recipe'
    )

    recipe = models.ForeignKey(
        Recipe, 
        on_delete=models.CASCADE,
        related_name='ingredients'
    )

class RecipeImage(models.Model):
    image = models.ImageField(upload_to='images/', null=False, blank=False)
    description = models.CharField(max_length=255)
    recipe = models.ForeignKey(
        Recipe, 
        on_delete=models.CASCADE,
        related_name='images',
        null = True
    )



    