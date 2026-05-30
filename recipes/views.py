from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.db.models import Q
from .models import Recipe, Category

def home(request):
    popular_recipes = Recipe.objects.filter(is_popular=True)[:6]
    categories = Category.objects.all()
    return render(request, 'recipes/home.html', {
        'popular_recipes': popular_recipes,
        'categories': categories,
    })

def recipe_list(request):
    recipes = Recipe.objects.select_related('category').all()
    query = request.GET.get('q', '')
    category_slug = request.GET.get('category', '')

    if query:
        recipes = recipes.filter(Q(name__icontains=query) | Q(description__icontains=query))
    if category_slug:
        recipes = recipes.filter(category__slug=category_slug)

    paginator = Paginator(recipes, 9)
    page = request.GET.get('page', 1)
    page_obj = paginator.get_page(page)

    categories = Category.objects.all()
    return render(request, 'recipes/recipe_list.html', {
        'page_obj': page_obj,
        'query': query,
        'category_slug': category_slug,
        'categories': categories,
    })

def recipe_detail(request, slug):
    recipe = get_object_or_404(Recipe, slug=slug)
    related = Recipe.objects.filter(category=recipe.category).exclude(id=recipe.id)[:4]
    return render(request, 'recipes/recipe_detail.html', {
        'recipe': recipe,
        'related_recipes': related,
    })

def search_ajax(request):
    query = request.GET.get('q', '')
    if query and len(query) >= 2:
        recipes = Recipe.objects.filter(Q(name__icontains=query) | Q(category__name__icontains=query)).values('name', 'slug', 'cooking_time')[:8]
        return JsonResponse({'results': list(recipes)})
    return JsonResponse({'results': []})

def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    recipes = Recipe.objects.filter(category=category)
    paginator = Paginator(recipes, 9)
    page_obj = paginator.get_page(request.GET.get('page', 1))
    return render(request, 'recipes/recipe_list.html', {
        'page_obj': page_obj,
        'current_category': category,
        'category_slug': slug,
        'categories': Category.objects.all(),
    })
