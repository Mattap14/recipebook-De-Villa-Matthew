from django.shortcuts import render, redirect
from .models import Recipe, Ingredient, RecipeIngredient
from django.contrib.auth.decorators import login_required
from .forms import RecipeForm, RecipeImageForm

def recipe_list(request):
    recipes = Recipe.objects.all()
    ctx ={
        'recipes': recipes
    }
    return render(request, 'ledger/recipes.html', ctx)

@login_required
def add_recipes(request):
    recipes = Recipe.objects.all()
    ingredients = Ingredient.objects.all()
    quantities = RecipeIngredient.objects.all()
    ctx = {
        'recipes': recipes, 'ingredients': ingredients, 'quantities': quantities
    }
    if(request.method == 'POST'):
        r = Recipe()
        r.name = request.POST.get('recipe_name')
        r.author = request.user.profile
        r.save()
        i = Ingredient()
        i.name = request.POST.get('ingredient')
        i.save()
        q = RecipeIngredient()
        q.recipe = r
        q.ingredient = i
        q.quantity = request.POST.get('quantity')
        q.save()
        return redirect("ledger:recipes-list")
       
    else:
        return render(request, 'ledger/addrecipes.html', ctx)
    
@login_required 
def add_images(request, pk):
    recipe = Recipe.objects.get(id=pk)
    if request.method == 'POST':
        form = RecipeImageForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.save()
            image.recipe = recipe
            image.save()
            return redirect('ledger:recipe-detail', id=recipe.id)
    else:
        form = RecipeImageForm()
    ctx = {
        'form': form, 'recipe': recipe, 
    }
    return render(request, 'ledger/addimages.html', ctx)

@login_required        
def recipe_detail(request, id):
    ctx = { 'recipe': Recipe.objects.get(id=id) }
    return render(request, 'ledger/recipedetail.html', ctx)

