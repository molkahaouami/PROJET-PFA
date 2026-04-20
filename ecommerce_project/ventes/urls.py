from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_ventes, name='liste_ventes'),
]