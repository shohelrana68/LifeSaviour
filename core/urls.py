from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('donor-register/', views.donor_register, name='donor_register'),

    path('donor-login/', views.donor_login, name='donor_login'),

    path('blood-request/', views.blood_request, name='blood_request'),

    path('admin-login/', views.admin_login, name='admin_login'),
    path('compatibility/',views.compatibility, name='compatibility'),
    path('emergency/', views.emergency, name='emergency'),
    path('donor-dashboard/',views.donor_dashboard,name='donor_dashboard'),
path(
    'donor-logout/',
    views.donor_logout,
    name='donor_logout'
),
path(
    'hospitals/',
    views.hospitals,
    name='hospitals'
),
path(
    'plasma/',
    views.plasma,
    name='plasma'
),
path(
    'user-login/',
    views.user_login,
    name='user_login'
),


path(
    'user-dashboard/',
    views.user_dashboard,
    name='user_dashboard'
),
path(
    'toggle-availability/',
    views.toggle_availability,
    name='toggle_availability'
),
path(
    'available-donors/',
    views.available_donors,
    name='available_donors'
),
path(
    'user-register/',
    views.user_register,
    name='user_register'
),
]