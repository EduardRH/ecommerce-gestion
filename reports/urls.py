from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('export-pdf/', views.export_products_pdf, name='export_pdf'),
]
