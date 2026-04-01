from django.urls import path
from .views import student_summary

urlpatterns = [
    path('summary/<int:student_id>/', student_summary),
]
