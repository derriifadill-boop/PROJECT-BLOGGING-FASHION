# apps/core/serializers.py
from rest_framework import serializers
from .models import Kategori, Artikel
from django.contrib.auth.models import User

class KategoriSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kategori
        fields = ['id', 'nama', 'slug', 'deskripsi', 'created_at']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class ArtikelSerializer(serializers.ModelSerializer):
    kategori_nama = serializers.ReadOnlyField(source='kategori.nama')
    penulis_username = serializers.ReadOnlyField(source='penulis.username')
    
    class Meta:
        model = Artikel
        fields = ['id', 'judul', 'slug', 'isi', 'kategori', 'kategori_nama', 
                  'gambar', 'penulis', 'penulis_username', 'created_at', 'updated_at']
        read_only_fields = ['penulis', 'slug', 'created_at', 'updated_at']