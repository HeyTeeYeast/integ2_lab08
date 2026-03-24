from django.shortcuts import render, redirect
from django.http import HttpResponse
from firebase_config import db

def home(request):
    return render(request, 'login.html')

def save_user(request):
    if request.user.is_authenticated:
        user_data = {
            "username": request.user.username,
            "email": request.user.email if request.user.email else "Hidden/No Email",
        }
        db.collection("users").document(request.user.username).set(user_data)
        return redirect('/dashboard/')
    return redirect('/')

def dashboard(request):
    users = db.collection("users").stream()
    user_list = []
    for user in users:
        user_list.append(user.to_dict())
    
    return render(request, 'dashboard.html', {'users': user_list})