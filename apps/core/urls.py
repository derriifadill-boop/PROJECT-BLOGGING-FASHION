# apps/core/urls.py
from django.urls import path
from . import views
from .authentication import login_view, register_view, logout_view
from rest_framework.routers import DefaultRouter
from .api import ArtikelViewSet
from .views import galeri_list_view, galeri_detail_view

# Buat router untuk API
router = DefaultRouter()
router.register(r'api/artikel', ArtikelViewSet, basename='api-artikel')

urlpatterns = [
    path('', views.home_view, name='home'),
    path('tentang/', views.about_view, name='tentang'),
    path('kontak/', views.contact_view, name='kontak'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('dashboard/member/', views.dashboard_member_view, name='dashboard_member'),
    path('galeri/', galeri_list_view, name='galeri_list'),
    path('galeri/<slug:slug>/', galeri_detail_view, name='galeri_detail'),
    
    # CRUD Kategori
    path('kategori/', views.kategori_list, name='kategori_list'),
    path('kategori/tambah/', views.kategori_create, name='kategori_create'),
    path('kategori/edit/<int:pk>/', views.kategori_edit, name='kategori_edit'),
    path('kategori/hapus/<int:pk>/', views.kategori_delete, name='kategori_delete'),
    
    # CRUD Artikel
    path('artikel/', views.artikel_list, name='artikel_list'),
    path('artikel/tambah/', views.artikel_create, name='artikel_create'),
    path('artikel/edit/<int:pk>/', views.artikel_edit, name='artikel_edit'),
    path('artikel/hapus/<int:pk>/', views.artikel_delete, name='artikel_delete'),

    # USER MANAGEMENT
    path('users/', views.user_list_view, name='user_list'),
    path('users/edit/<int:pk>/', views.user_edit_view, name='user_edit'),
    path('users/hapus/<int:pk>/', views.user_delete_view, name='user_delete'),
]

urlpatterns += router.urls