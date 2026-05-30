from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),
    path('dashboard/', views.dashboard, name='admin_dashboard'),
    path('recipes/', views.recipe_list, name='admin_recipe_list'),
    path('recipes/add/', views.recipe_add, name='admin_recipe_add'),
    path('recipes/<int:pk>/edit/', views.recipe_edit, name='admin_recipe_edit'),
    path('recipes/<int:pk>/delete/', views.recipe_delete, name='admin_recipe_delete'),
    path('categories/', views.category_list, name='admin_category_list'),
    path('categories/add/', views.category_add, name='admin_category_add'),
    path('categories/<int:pk>/edit/', views.category_edit, name='admin_category_edit'),
    path('categories/<int:pk>/delete/', views.category_delete, name='admin_category_delete'),
]
