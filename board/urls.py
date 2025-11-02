from django.urls import path
from . import views

app_name = 'board'

urlpatterns = [
    path('', views.ad_list, name='ad_list'),
    path('ads/<int:pk>/', views.ad_detail, name='ad_detail'),
    path('ads/new/', views.ad_create, name='ad_create'),
    path('ads/<int:pk>/respond/', views.response_create, name='response_create'),
    path('responses/moderation/', views.responses_moderation, name='responses_moderation'),
    path('responses/<int:response_id>/accept/', views.accept_response, name='accept_response'),
    path('categories/<slug:slug>/subscribe/', views.toggle_category_subscription, name='toggle_category_subscription'),

    # регистрация / подтверждение
    path('signup/', views.signup_view, name='signup'),
    path('verify-email/', views.verify_email_view, name='verify_email'),
]