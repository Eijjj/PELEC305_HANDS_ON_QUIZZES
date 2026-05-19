from django.urls import path

from . import views


urlpatterns = [
    path('', views.register_event, name='register_event'),
    path('register/', views.register_event, name='register_event_alt'),
]
