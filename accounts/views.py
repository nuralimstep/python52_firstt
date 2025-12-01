from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm

def login_register(request):
    if request.method == 'POST':
        if 'login' in request.POST:
            form = AuthenticationForm(data=request.POST)
            reg_form = RegisterForm()
            if form.is_valid():
                user = form.get_user()
                login(request, user)
                return redirect('/')  # или redirect('index')
        elif 'register' in request.POST:
            reg_form = RegisterForm(request.POST)
            form = AuthenticationForm()
            if reg_form.is_valid():
                user = reg_form.save(commit=False)
                user.set_password(reg_form.cleaned_data['password'])
                user.save()
                login(request, user)
                return redirect('/')
    else:
        form = AuthenticationForm()
        reg_form = RegisterForm()

    # возвращаем render в любом случае
    return render(request, 'accounts/login_register.html', {
        'form': form,
        'reg_form': reg_form
    })
