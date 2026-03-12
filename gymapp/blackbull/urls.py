from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('membership/',views.membership,name='membership'),
    path('join/', views.join, name='join'),
    path('attendance/', views.attendance, name='attendance'),
    path('contact/', views.contact, name='contact'),
    path('admin_login/', views.admin_login, name='admin_login'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    


]
