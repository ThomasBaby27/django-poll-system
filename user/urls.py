from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.user_login, name='user_login'),
    path('vote-history/', views.vote_history, name='vote_history'),  
    path('poll/<int:poll_id>/results/', views.poll_results, name='poll_results'),  
    path('signup/', views.user_signup, name='user_signup'),  
    path('logout/', views.user_logout, name='user_logout'),
    path('home/', views.user_home, name='user_home'),
]
