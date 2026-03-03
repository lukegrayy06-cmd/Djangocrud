from pyexpat.errors import messages

from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import Student
from django.contrib import messages
from .forms import RegisterForm, StudentForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')  # redirect to login page if not logged in
def admindashboard(request):
    # fetch student records
    return render(request, 'admindashboard.html')
# Create your views here.
def home(request):
    return render(request, 'index.html')
def student_form_view(request):
    form = StudentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('index') 
    return render(request, 'admin/studentform.html', {'form': form})
def admindashboard(request):
    students = Student.objects.all()
    return render(request, 'admin/admindashboard.html', {'students': students})
#update 
def update_student(request, id):
    student = Student.objects.get(id=id)
    form = StudentForm( instance=student)
    if form.is_valid():
        form.save()
        return redirect('admindashboard')
    return render(request, 'admin/studentform.html', {'form': form})
#delete 
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('admindashboard')
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful. You can now log in.')
            return redirect('login')  # Redirect to the login page after successful registration
    else:
        form = RegisterForm()
    

    return render(request, 'register.html', {'form': form})
#r-read-retrive records from database
def read(request):
    students = Student.objects.all()
    return render(request, 'admindashboard.html', {'students': students})
#c-create records in database
def create(request):
    form = StudentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('admindashboard') 
    return render(request, 'admin/studentform.html', {'form': form})
#login user
def login_user(request):
    form = AuthenticationForm(request.POST or None)
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_superuser:
                return redirect('admindashboard')  # Redirect to admin dashboard for superusers
            else:
                return redirect('userdashboard')  # Redirect to user dashboard for regular users
            return redirect('admindashboard')  # Redirect to a success page after login
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html', {'form': form})
def userdashboard(request):
    return render(request, 'userdashboard.html')
def logout_user(request):
    logout(request)
    return redirect('login')  # Redirect to the login page after logout