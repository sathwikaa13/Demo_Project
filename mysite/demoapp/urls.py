from django.contrib import admin
from django.urls import path
from .import views 
urlpatterns = [
    path('',views.homePage,name ='index'),
    path('aboutus',views.aboutUs,name='aboutus'),
    path('servicepage',views.servicePage,name='serviceus'),
    path('contactus',views.contactus, name='contactus'),
    path('add',views.addition, name='add'),
]