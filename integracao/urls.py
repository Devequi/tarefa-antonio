from django.urls import path
from .views import buscar_cep

urlpatterns = [
    path('consulta-cep/<str:cep>/', buscar_cep, name='buscar_cep'),
]
