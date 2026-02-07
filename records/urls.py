from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('check-records/', views.check_records, name='check_records'),
]
