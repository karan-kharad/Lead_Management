from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/',              views.dashboard,   name='dashboard'),
    path('login/',        views.CustomLoginView.as_view(), name='login'),
    path('register/',     views.register,    name='register'),
    path('leads/',        views.lead_list,   name='lead_list'),
    path('leads/add/',    views.add_lead,    name='add_lead'),
    path('leads/<int:pk>/edit/', views.update_lead, name='update_lead'),
]