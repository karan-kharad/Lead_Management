from django.urls import path
from . import views

urlpatterns = [
    path('',              views.dashboard,   name='dashboard'),
    path('leads/',        views.lead_list,   name='lead_list'),
    path('leads/add/',    views.add_lead,    name='add_lead'),
    path('leads/<int:pk>/edit/', views.update_lead, name='update_lead'),
]