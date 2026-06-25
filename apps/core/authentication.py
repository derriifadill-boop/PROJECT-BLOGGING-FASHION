# apps/core/authentication.py
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.contrib import messages

def login_view(request):
    if request.user.is_authenticated:
        # Kalo udah login, redirect berdasarkan grup
        if request.user.groups.filter(name='Member').exists():
            return redirect('dashboard_member')
        else:
            return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            auth_login(request, user)
            
            # CEK GRUP USER - Redirect sesuai role
            if user.groups.filter(name='Member').exists():
                # User Member (biasa) -> ke dashboard member
                return redirect('dashboard_member')
            else:
                # User Admin atau Editor -> ke dashboard admin
                return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'core/login.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        
        if password != password_confirm:
            messages.error(request, 'Passwords do not match')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
        elif User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            auth_login(request, user)
            messages.success(request, 'Registration successful')
            
            # SETELAH REGISTER, user baru gak punya grup (default)
            # Arahkan ke dashboard (tapi nanti di dashboard_view
            # bakal redirect ke dashboard_member karena gak punya grup Admin/Editor)
            return redirect('dashboard')
    
    return render(request, 'core/register.html')

def logout_view(request):
    auth_logout(request)
    return redirect('home')