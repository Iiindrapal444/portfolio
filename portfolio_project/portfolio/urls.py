from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('projects/', views.projects_list, name='projects'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
