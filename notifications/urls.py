from django.urls import path
from . import views

app_name = 'notifications'

urlpatterns = [
    path('api/', views.api_notifications, name='api'),
]
