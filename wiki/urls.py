# wiki/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from django.views.generic import TemplateView
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create, name='create'),
    path('edit/<int:pk>/', views.edit, name='edit'),        
    path('delete/<int:pk>/', views.delete, name='delete'),    
    path('detail/<int:pk>/', views.detail, name='detail'),    

    path('login/', auth_views.LoginView.as_view(template_name='wiki/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('logged_out/', TemplateView.as_view(template_name='wiki/logged_out.html'), name='logged_out'),
    path('signup/', views.signup, name='signup'),
    # お問い合わせ
    path('contact/', views.contact, name='contact'),
    path('contact/thanks/', views.contact_thanks, name='contact_thanks'),
]