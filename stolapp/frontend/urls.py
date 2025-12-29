from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('student/', views.student_home, name='student_home'),
    path('cook/', views.cook_home, name='cook_home'),
]