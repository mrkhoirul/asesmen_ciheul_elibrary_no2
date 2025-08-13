from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):
    error_messages = {
        'min_length': 'Kata sandi ini harus terdiri dari minimal 8 karakter dan harus huruf kapital, huruf kecil, dan angka.',
        'required': 'Kolom ini wajib diisi.',
        'password_mismatch': 'Kata sandi dan konfirmasi kata sandi tidak cocok.',
        'invalid': 'Alamat email tidak valid.'
    }

    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email address'}), required=True)
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control border-end-0', 'placeholder': 'Password'}), required=True)
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control border-end-0', 'placeholder': 'Konfirmasi Password'}), required=True)

    email.error_messages.update({
        'required': error_messages['required'],
        'invalid': error_messages['invalid']
    })
    password1.error_messages.update({
        'required': error_messages['required'],
        'min_length': error_messages['min_length'],
        'password_mismatch': error_messages['password_mismatch']
    })
    password2.error_messages.update({
        'required': error_messages['required'],
        'min_length': error_messages['min_length'],
        'password_mismatch': error_messages['password_mismatch']
    })

    class Meta:
        model = User
        fields = ('email', 'password1', 'password2')

class LoginForm(forms.Form):
    error_messages = {
        'required': 'Kolom ini wajib diisi.',
        'invalid': 'Alamat email tidak valid.'
    }

    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email address'}), required=True)
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control border-end-0', 'placeholder': 'Password'}), required=True)

    email.error_messages.update({
        'required': error_messages['required'],
        'invalid': error_messages['invalid']
    })
    password.error_messages.update({
        'required': error_messages['required']
    })