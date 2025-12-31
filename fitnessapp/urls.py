

from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.register,name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # Members
    path('members/', views.members_list, name='members_list'),
    path('members/add/', views.member_create, name='member_create'),
    path('members/<int:pk>/edit/', views.member_update, name='member_update'),
    path('members/<int:pk>/delete/', views.member_delete, name='member_delete'),

    # Trainers
    path('trainers/', views.trainers_list, name='trainers_list'),
    path('trainers/add/', views.trainer_create, name='trainer_create'),
    path('trainers/<int:pk>/edit/',views.trainer_update, name='trainer_update'),

    # Sessions
    path('schedule/', views.schedule, name='schedule'),
    path('schedule/add/', views.session_create, name='session_create'),

    # signup
    # path('', views.dashboard, name='dashboard'),
    # Members, Trainers, Sessions...
    # path('signup/', views.signup, name='signup'),

]




#     path('', views.index, name='index'),
#     path('layout/', views.layout, name='layout'), 
#     path('create/', views.tweet_create, name='tweet_create'), 
#     path('list/',views.tweet_list,name='tweet_list'),

#     path('<int:tweet_id>/edit/', views.tweet_edit, name='tweet_edit'),
#     path('<int:tweet_id>/delete/', views.tweet_delete, name='tweet_delete'),  
#     path('register/', views.register, name='register'),    
# ]
    # path('', views.home, name='home'),
    # path('members/', views.member_list, name='member_list'),
    # path('members/new/', views.member_create, name='member_create'),
    # path('members/edit/<int:pk>/', views.member_edit, name='member_edit'),
    # path('members/delete/<int:pk>/', views.member_delete, name='member_delete'),




    # path('gym/',views.gymproject.as_view(),name="gymproject"),
    # path('home/',views.Home.as_view(),name="Home"),
    # path('reg/',views.Register.as_view(),name="Register"),
    # path('admin/', admin.site.urls),
    # path('cl1/',views.home.as_view(),name="home"),
    # path('cl2/',views.index.as_view(),name="index"),
    # path('manu/',views.my_name.as_view(),name="my_name"),
    # path('manu1/',views.manu1.as_view(),name="manu1")

