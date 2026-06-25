# apps/core/forms.py
from django import forms
from .models import Kategori, Artikel

class KategoriForm(forms.ModelForm):
    class Meta:
        model = Kategori
        fields = ['nama', 'deskripsi']
        widgets = {
            'nama': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Masukkan nama kategori'
            }),
            'deskripsi': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 4,
                'placeholder': 'Deskripsi kategori (opsional)'
            }),
        }

class ArtikelForm(forms.ModelForm):
    class Meta:
        model = Artikel
        fields = ['judul', 'kategori', 'isi', 'gambar']
        widgets = {
            'judul': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Masukkan judul artikel'
            }),
            'kategori': forms.Select(attrs={'class': 'form-input'}),
            'isi': forms.Textarea(attrs={        
                'id': 'ckeditor-isi',            
                'class': 'form-input',
            }),
            'gambar': forms.ClearableFileInput(attrs={'class': 'form-input'})
        }