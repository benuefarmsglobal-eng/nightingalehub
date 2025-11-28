from django.urls import path
from . import views

urlpatterns = [
    path('',views.main,name='main'),
    path('video_list/',views.video_list,name='video_list'),
    path('video_detail/',views.video_detail,name='video_detail'),
    path('truth/',views.truth,name='truth'),
    path('save_video/',views.save_video,name='save_video'),
    path('register/', views.RegisterView, name='register'),
    path('login/', views.LoginView, name='login'),
    path('profile/', views.profile, name='profile'),
    path('follow/<int:user_id>/', views.follow, name='follow'),
    path('unfollow/<str:username>/', views.unfollow, name='unfollow'),
    path('following/', views.following, name='following'),
    path('followers/', views.followers, name='followers'),
    path('create_post/', views.create_post, name='create_post'),
    path('feed/', views.feed, name='feed'),
    path('user/<int:user_id>/', views.user_profile, name='user_profile'),
    path('create_challenge/', views.create_challenge, name='create_challenge'),
    path('accept_challenge/<int:challenge_id>/', views.accept_challenge, name='accept_challenge'),
    path('complete_challenge/<int:challenge_id>/', views.complete_challenge, name='complete_challenge'),
    path('fail_challenge/<int:challenge_id>/', views.fail_challenge, name='fail_challenge'),
    path('challenges/', views.challenges, name='challenges'),
    path('wallet/', views.wallet_view, name='wallet'),
    path('deposit/',views.deposit_view,name='deposit'),
    path('withdrawa/',views.withdraw_view,name='withdrawal'),
    path('challenges/<int:acceptance_id>/submit/',views.submit_challenge,name='submit_challenge'),
    
]
