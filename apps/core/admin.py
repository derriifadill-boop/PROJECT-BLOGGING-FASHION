# apps/core/admin.py
from django.contrib import admin
from .models import Kategori, Artikel
from .models import Album, Foto

class FotoInline(admin.TabularInline):
    model = Foto
    extra = 3
    fields = ['judul', 'gambar', 'is_featured', 'deskripsi']
    readonly_fields = ['created_at']

@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ['nama', 'slug', 'created_at']
    search_fields = ['nama']
    readonly_fields = ['slug', 'created_at']
    inlines = [FotoInline]


@admin.register(Foto)
class FotoAdmin(admin.ModelAdmin):
    list_display = ['judul', 'album', 'is_featured', 'created_at']
    list_filter = ['album', 'is_featured']
    search_fields = ['judul']
    readonly_fields = ['slug', 'created_at']

@admin.register(Kategori)
class KategoriAdmin(admin.ModelAdmin):
    list_display = ['id', 'nama', 'slug', 'created_at']
    search_fields = ['nama']
    prepopulated_fields = {'slug': ('nama',)}

@admin.register(Artikel)
class ArtikelAdmin(admin.ModelAdmin):
    list_display = ['id', 'judul', 'kategori', 'penulis', 'created_at']
    list_filter = ['kategori', 'penulis', 'created_at']
    search_fields = ['judul', 'isi']
    prepopulated_fields = {'slug': ('judul',)}