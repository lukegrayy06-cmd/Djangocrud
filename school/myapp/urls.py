from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='index'),   # <-- add this
    path('add/', views.student_form_view, name='add'),
    path('admindashboard/', views.admindashboard, name='admindashboard'),
    path('update/<int:id>/', views.update_student, name='update_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
    path('register/', views.register, name='register'),
    path('read/', views.read, name='read'),
    path('create/', views.create, name='create'),
    path('login/', views.login_user, name='login'),
    path('user/', views.userdashboard, name='userdashboard'),
    path('logout/', views.logout_user, name='logout'),
]
