from django.shortcuts import render, redirect 
from django.contrib.auth import login
from django.contrib import messages 
from .forms import RegisterForm 

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)  # ✅ renamed to 'form'
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('home')
    else:                                  # ✅ 'else' handles GET requests
        form = RegisterForm()

    return render(request, 'users/register.html', {'form': form})  # ✅ outside the if/else