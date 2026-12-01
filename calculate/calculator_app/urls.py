from django.urls import path
from . import views

urlpatterns = [
    path('', views.cal, name='cal'),
    path('calculator/', views.cal, name='cal'),
]
