from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='index'),
    path('delivery/', views.delivery_order, name='delivery_order'),  # ← name='delivery_order

]
