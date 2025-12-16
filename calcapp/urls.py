from django.urls import path
from . import views 

urlpatterns = [
    path('', views.login_view, name='login'),
    path('calculator/', views.calculator_view, name='calculator'),
    path('logout/', views.logout_view, name='logout'),
]