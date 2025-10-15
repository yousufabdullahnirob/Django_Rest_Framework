from django.urls import path, include
from . import views
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'people', views.peopleviewset)

urlpatterns = [
    path('', include(router.urls)),
    path('index/', views.index, name='index'),
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('loginAPI/', views.loginAPI, name='loginAPI'),
]
