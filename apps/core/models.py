# apps/core/models.py
from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class Kategori(models.Model):
    nama = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    deskripsi = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nama)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.nama
    
    class Meta:
        verbose_name_plural = "Kategori"
        ordering = ['-created_at']

class Artikel(models.Model):
    judul = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    isi = models.TextField()  # <-- TextField biasa
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE, related_name='artikels')
    gambar = models.ImageField(upload_to='artikel/', blank=True, null=True)
    penulis = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.judul)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.judul
    
    class Meta:
        verbose_name_plural = "Artikel"
        ordering = ['-created_at']

class Album(models.Model):
    nama = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    deskripsi = models.TextField(blank=True, null=True)
    cover = models.ImageField(upload_to='galeri/covers/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nama)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nama

    class Meta:
        verbose_name_plural = "Album"
        ordering = ['-created_at']

class Foto(models.Model):
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='fotos')
    judul = models.CharField(max_length=200)
    slug = models.SlugField(blank=True)
    gambar = models.ImageField(upload_to='galeri/fotos/')
    deskripsi = models.TextField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.judul)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.judul

    class Meta:
        verbose_name_plural = "Foto"
        ordering = ['-created_at']