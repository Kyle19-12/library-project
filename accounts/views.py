from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from .forms import RegisterForm, ContactForm

BOOKS = [
    {'title': 'The Great Gatsby', 'author': 'F. Scott Fitzgerald'},
    {'title': 'To Kill a Mockingbird', 'author': 'Harper Lee'},
    {'title': '1984', 'author': 'George Orwell'},
    {'title': 'Pride and Prejudice', 'author': 'Jane Austen'},
]

CATEGORIES = ['Fiction', 'Science', 'History', 'Technology', 'Children', 'Biography']


def home(request):
    return render(request, 'accounts/home.html', {'books': BOOKS, 'categories': CATEGORIES})


def about(request):
    return render(request, 'accounts/about.html')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Welcome! Your account was created.')
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            print('CONTACT MESSAGE:', form.cleaned_data)
            messages.success(request, 'Thanks! We received your message.')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'accounts/contact.html', {'form': form})