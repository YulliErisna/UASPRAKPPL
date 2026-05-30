from django import forms
from .models import Recipe, Category
from django.utils.text import slugify

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['name', 'category', 'description', 'ingredients', 'steps', 'cooking_time', 'servings', 'difficulty', 'image', 'is_popular']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama resep...'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Deskripsi resep...'}),
            'ingredients': forms.Textarea(attrs={'class': 'form-control', 'rows': 6, 'placeholder': 'Masukkan bahan (satu per baris)...'}),
            'steps': forms.Textarea(attrs={'class': 'form-control', 'rows': 8, 'placeholder': 'Langkah memasak (satu per baris)...'}),
            'cooking_time': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Menit'}),
            'servings': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Porsi'}),
            'difficulty': forms.Select(attrs={'class': 'form-select'}),
            'image': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'is_popular': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def save(self, commit=True):
        instance = super().save(commit=False)
        if not instance.slug:
            instance.slug = slugify(instance.name)
        if commit:
            instance.save()
        return instance

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'slug', 'icon', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama kategori...'}),
            'slug': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'slug-kategori...'}),
            'icon': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'bi-egg-fried'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
