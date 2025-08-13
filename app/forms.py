from django import forms
from .models import Book
from django.contrib.auth import get_user_model
from django.forms.widgets import ClearableFileInput

User = get_user_model()

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['file', 'title', 'description', 'author', 'genre', 'year', 'pages']
        widgets = {
            'file': forms.ClearableFileInput(attrs={'class': 'form-control', 'placeholder': 'File Buku'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Judul Buku'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Deskripsi Buku'}),
            'author': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Penulis'}),
            'genre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Genre'}),
            'year': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Tahun Terbit'}),
            'pages': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Number of Pages'}),
        }

    def clean_file(self):
        f = self.cleaned_data.get('file')
        if f and not f.name.lower().endswith('.pdf'):
            self.add_error('file', 'Hanya file PDF yang diizinkan.')
        return f
