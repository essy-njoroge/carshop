
from django.contrib import admin
from django.urls import path,include
from carapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
    path('about/', views.about),
    path('gallery/', views.gallery),
]
