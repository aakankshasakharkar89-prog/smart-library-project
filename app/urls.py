from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('books/', views.index, name='index'),
    path('delete/<int:id>/', views.delete_book, 
        name='delete_book'),
        path('student/',views.student, name='student' ),
]