from django.urls import path
from . import views

app_name = 'buddy'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('feedback/', views.feedback, name='feedback'),
    path('tours/', views.tours, name='tours'),
    path('tours/<slug:slug>/', views.tour_detail, name='tour_detail'),
    path('work/<slug:slug>/', views.work_detail, name='work_detail'),
    path("submit_feedback/", views.submit_feedback, name="submit_feedback"),
    # API endpoints
    path('api/tours/', views.api_tours, name='api_tours'),
    path('api/tours/<slug:slug>/', views.api_tour_detail, name='api_tour_detail'),
    path('api/works/', views.api_works, name='api_works'),
    path('api/team/', views.api_team_members, name='api_team_members'),
]
