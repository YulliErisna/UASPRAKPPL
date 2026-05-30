from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.text import slugify
from django.http import JsonResponse
from recipes.models import Recipe, Category
from recipes.forms import RecipeForm, CategoryForm

ICON_LIST = [
    'bi-egg-fried','bi-cup-hot','bi-basket2','bi-heart-pulse',
    'bi-cake2','bi-fire','bi-fish','bi-tree','bi-flower1',
    'bi-droplet','bi-lightning','bi-brightness-high','bi-star',
    'bi-award','bi-gem','bi-house','bi-shop',
]

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('admin_dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Username atau password salah, atau bukan akun admin.')
    return render(request, 'accounts/login.html')

def admin_logout(request):
    logout(request)
    return redirect('admin_login')

@login_required
def dashboard(request):
    return render(request, 'admin_panel/dashboard.html', {
        'total_recipes': Recipe.objects.count(),
        'total_categories': Category.objects.count(),
        'recent_recipes': Recipe.objects.order_by('-created_at')[:5],
        'popular_recipes': Recipe.objects.filter(is_popular=True).count(),
    })

@login_required
def recipe_list(request):
    recipes = Recipe.objects.select_related('category').all()
    query = request.GET.get('q', '')
    if query:
        recipes = recipes.filter(name__icontains=query)
    return render(request, 'admin_panel/recipe_list.html', {'recipes': recipes, 'query': query})

@login_required
def recipe_add(request):
    form = RecipeForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        recipe = form.save(commit=False)
        if not recipe.slug:
            base = slugify(recipe.name)
            slug = base
            i = 1
            from recipes.models import Recipe as R
            while R.objects.filter(slug=slug).exists():
                slug = f"{base}-{i}"; i += 1
            recipe.slug = slug
        recipe.save()
        messages.success(request, 'Resep berhasil ditambahkan!')
        return redirect('admin_recipe_list')
    return render(request, 'admin_panel/recipe_form.html', {'form': form, 'title': 'Tambah Resep'})

@login_required
def recipe_edit(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    form = RecipeForm(request.POST or None, request.FILES or None, instance=recipe)
    if form.is_valid():
        form.save()
        messages.success(request, 'Resep berhasil diperbarui!')
        return redirect('admin_recipe_list')
    return render(request, 'admin_panel/recipe_form.html', {'form': form, 'title': 'Edit Resep', 'recipe': recipe})

@login_required
def recipe_delete(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == 'POST':
        recipe.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

@login_required
def category_list(request):
    return render(request, 'admin_panel/category_list.html', {
        'categories': Category.objects.all()
    })

@login_required
def category_add(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Kategori berhasil ditambahkan!')
        return redirect('admin_category_list')
    return render(request, 'admin_panel/category_form.html', {
        'form': form, 'title': 'Tambah Kategori', 'icon_list': ICON_LIST
    })

@login_required
def category_edit(request, pk):
    category = get_object_or_404(Category, pk=pk)
    form = CategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        messages.success(request, 'Kategori berhasil diperbarui!')
        return redirect('admin_category_list')
    return render(request, 'admin_panel/category_form.html', {
        'form': form, 'title': 'Edit Kategori', 'category': category, 'icon_list': ICON_LIST
    })

@login_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})
