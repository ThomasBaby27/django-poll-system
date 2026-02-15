from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),
    path('home/', views.admin_home, name='admin_home'),
    path('create/', views.create_poll, name='create_poll'),
    path('edit/<int:poll_id>/', views.edit_poll, name='edit_poll'),
    path('list/', views.poll_list, name='poll_list'),
    path('results/<int:poll_id>/', views.poll_results_admin, name='poll_results_admin'),

]
