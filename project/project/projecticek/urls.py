from django.urls import path
from . import views

urlpatterns = [
    path('clients', views.admin_klients, name='admin_klients'),
    path('datawork', views.datawork, name='datawork'),
    path('datawork/save/', views.save_klient, name='save_klient'),
    path('datawork/delete/<int:id>/', views.delete_klient, name='delete_klient'),
]