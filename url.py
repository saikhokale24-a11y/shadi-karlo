from django.urls import path
from django.contrib.auth import views as auth_views

from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='matrimony/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path('search/', views.search, name='search'),

    path(
        'profile/<str:username>/',
        views.profile,
        name='profile'
    ),

    path(
        'edit-profile/',
        views.edit_profile,
        name='edit_profile'
    ),

    path(
        'interest/send/<int:user_id>/',
        views.send_interest,
        name='send_interest'
    ),

    path('interests/', views.interests, name='interests'),

    path(
        'interest/respond/<int:interest_id>/<str:action>/',
        views.respond_interest,
        name='respond_interest'
    ),

    path(
        'favourite/<int:user_id>/',
        views.toggle_favourite,
        name='toggle_favourite'
    ),
]
