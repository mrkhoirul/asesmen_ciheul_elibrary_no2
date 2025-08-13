from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from django.contrib import messages
from .forms import ProfileForm, UserForm, CustomPasswordChangeForm

@login_required
def profile_view(request):
    return render(request, 'profil/profil.html', {
        'user': request.user
    })

@login_required
def edit_profile_view(request):
    if request.method == 'POST':
        user_form = UserForm(request.POST, instance=request.user)
        profil_form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if user_form.is_valid() and profil_form.is_valid():
            user_form.save()
            profil_form.save()
            messages.success(request, 'Profil berhasil diperbarui.')
            return redirect('profile')
    else:
        user_form = UserForm(instance=request.user)
        profil_form = ProfileForm(instance=request.user.profile)

    return render(request, 'profil/edit_profil.html', {
        'user_form': user_form,
        'profil_form': profil_form
    })

@login_required
def change_password_view(request):
    if request.method == 'POST':
        form = CustomPasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password berhasil diubah.')
            return redirect('profile')
    else:
        form = CustomPasswordChangeForm(user=request.user)

    return render(request, 'profil/change_password.html', {
        'form': form
    })
