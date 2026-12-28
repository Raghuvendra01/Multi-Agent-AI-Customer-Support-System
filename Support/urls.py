from django.urls import path, include
from . import views

urlpatterns = [
    path('chat/<int:order_id>/', views.chat, name="chat" ),
   
]