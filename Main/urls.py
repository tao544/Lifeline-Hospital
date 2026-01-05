from django.contrib import admin
from django.urls import path
from .import views
urlpatterns = [
    path('', views.home, name="home"),
    path('about/', views.about, name="about"),
    path('contact/', views.contact, name="contact"),
    path('departments/', views.departments, name="departments"),
    path('department-details/', views.departmentDetails, name="departmentDetails"),
    path('privacy/', views.privacy, name="privacy"),
    path('services/', views.services, name="services"),
    path('testimonials/', views.testimonials, name="testimonials"),
    path('terms/', views.terms, name="terms"),
    path('appointment/', views.appointment, name="appointment"),
    path('faq/', views.faq, name="faq"),
    path('doctors/', views.doctors, name="doctors"),
]