from django import forms
from .models import Student
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'grade', 'course']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control','placeholder':'Enter your name'}),
            'age': forms.NumberInput(attrs={'class': 'form-control','placeholder':'Enter your age'}),
            'grade': forms.TextInput(attrs={'class': 'form-control','placeholder':'Enter your grade'}),
            'course': forms.Select(
                choices=[
                    ('computer science', 'Computer Science'),
                    ('cyber security', 'Cyber Security'),
                    ('python', 'Python'),
                    ('django', 'Django'),
                    ('mit', 'MIT'),
                    ('data science', 'Data Science'),
                    ('artificial intelligence', 'Artificial Intelligence'),
                    ('machine learning', 'Machine Learning'),
                    ('web development', 'Web Development'),
                    ('mobile app development', 'Mobile App Development'),
                    ('networking', 'Networking'),
                    ('software engineering', 'Software Engineering'),
                    ('cloud computing', 'Cloud Computing'),
                ],
                attrs={'class': 'form-control'}
            ),
        }

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control','placeholder':'Enter your username'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control','placeholder':'Enter your first name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control','placeholder':'Enter your last name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control','placeholder':'Enter your email'}),
            'password1': forms.PasswordInput(attrs={'class': 'form-control','placeholder':'Enter your password'}),
            'password2': forms.PasswordInput(attrs={'class': 'form-control','placeholder':'Confirm your password'}),
        }