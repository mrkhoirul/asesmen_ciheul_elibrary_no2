from django.http import HttpResponseRedirect
from django.shortcuts import render
from .forms import LoginForm, RegisterForm
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView, LogoutView
from django.views import View
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import User
import re
from .backends import EmailBackend

class RegisterView(View):
    template_name = 'auth/register.html'
    redirect_authenticated_user = True
    form_valid = False

    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return HttpResponseRedirect('/')
        else:
            form = RegisterForm()
            return render(request, self.template_name, {'form': form, 'form_valid': self.form_valid})
        
    def post(self, request, *args, **kwargs):
        form = RegisterForm(request.POST)
        email = form.fields.get('email')
        password1 = form.fields.get('password1')
        password2 = form.fields.get('password2')
        emailValue = request.POST.get('email')
        password1Value = request.POST.get('password1')
        password2Value = request.POST.get('password2')

        if form.is_valid():
            if User.objects.filter(email=emailValue).exists():
                if form.errors.get('email'):
                    email.error_messages.update({'email': 'Alamat email sudah ada. Silakan gunakan alamat email lain.'})
                else:
                    form.add_error('email', 'Alamat email sudah ada. Silakan gunakan alamat email lain.')
                self.form_valid = False
                email.widget.attrs['class'] = 'form-control is-invalid'
                password1.widget.attrs['class'] = 'form-control border-end-0 is-valid'
                password2.widget.attrs['class'] = 'form-control border-end-0 is-valid'
            else:
                User.objects.create_user(
                    username=emailValue,
                    email=emailValue,
                    password=password1Value
                )
                self.form_valid = True
        
        if form.errors:
            self.form_valid = False
            if email == None or password1 == None or password2 == None:
                self.form_valid = False

            if emailValue == None:
                email.widget.attrs['class'] = 'form-control border-end-0 is-invalid'
            elif form.errors.get('email'):
                email.widget.attrs['class'] = 'form-control border-end-0 is-invalid'
            else:
                email.widget.attrs['class'] = 'form-control border-end-0 is-valid'

            if User.objects.filter(email=emailValue).exists():
                if form.errors.get('email'):
                    email.error_messages.update({'email': 'Alamat email sudah ada. Silakan gunakan alamat email lain.'})
                else:
                    form.add_error('email', 'Alamat email sudah ada. Silakan gunakan alamat email lain.')
                self.form_valid = False
                email.widget.attrs['class'] = 'form-control border-end-0 is-invalid'
                password1.widget.attrs['class'] = 'form-control border-end-0 is-valid'
                password2.widget.attrs['class'] = 'form-control border-end-0 is-valid'

            if password1Value == None:
                password1.widget.attrs['class'] = 'form-control border-end-0 is-invalid'

            if password2Value == None:
                password2.widget.attrs['class'] = 'form-control border-end-0 is-invalid'
            
            p = form.cleaned_data.get('password1')
            if not p or len(p) < 8 or not re.search(r'[A-Z]', p) or not re.search(r'[a-z]', p) or not re.search(r'\d', p):
                message = 'Kata sandi harus terdiri dari minimal 8 karakter dan harus huruf kapital, huruf kecil, dan angka.'
                password1.widget.attrs['class'] = 'form-control border-end-0 is-invalid'
                password2.widget.attrs['class'] = 'form-control border-end-0 is-invalid'
            elif form.errors.get('password1') or form.errors.get('password2'):
                password1.widget.attrs['class'] = 'form-control border-end-0 is-invalid'
                password2.widget.attrs['class'] = 'form-control border-end-0 is-invalid'
            else:
                password1.widget.attrs['class'] = 'form-control border-end-0 is-valid'
                password2.widget.attrs['class'] = 'form-control border-end-0 is-valid'
        return render(request, self.template_name, {'form': form, 'form_valid': self.form_valid, 'message': message if 'message' in locals() else None})

class CustomLoginView(LoginView):
    template_name = 'auth/login.html'
    redirect_authenticated_user = True

    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return HttpResponseRedirect('/')
        else:
            form = LoginForm()
            return render(request, self.template_name, {'form': form})
        
    def post(self, request, *args, **kwargs):
        form = LoginForm(request.POST)
        message = None
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            user = EmailBackend.authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                return HttpResponseRedirect('/')
            else:
                message = 'Alamat email atau kata sandi Anda salah. Silakan coba lagi.'
        else:
            if form.errors.get('email'):
                form.fields.get('email').widget.attrs['class'] = 'form-control is-invalid'
            else:
                form.fields.get('email').widget.attrs['class'] = 'form-control is-valid'

            if form.errors.get('password'):
                form.fields.get('password').widget.attrs['class'] = 'form-control border-end-0 is-invalid'
            else:
                form.fields.get('password').widget.attrs['class'] = 'form-control border-end-0 is-valid'
        return render(request, self.template_name, {'form': form, 'message': message})

class CustomLogoutView(LogoutView):
    next_page = '/'

    def post(self, request, *args, **kwargs):
        logout(request)
        return HttpResponseRedirect(self.next_page)