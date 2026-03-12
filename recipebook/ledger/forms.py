from django import forms
from .models import RecipeImage

class RecipeForm(forms.Form):
    recipe_name = forms.CharField(label='Recipe Name', max_length=100)
    ingredient_name = forms.CharField(label='Ingredient Name', max_length=100)
    quantity = forms.CharField(label='Quantity', max_length=50)

class RecipeImageForm(forms.ModelForm):
    class Meta:
        model = RecipeImage
        fields = ['image', 'description']
