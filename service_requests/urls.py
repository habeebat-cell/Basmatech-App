from django.urls import path
from . import views

urlpatterns = [
    path('new/', views.request_service, name='request_service'),
    path('dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('dashboard/<int:request_id>/', views.request_detail, name='request_detail'),
    path('dashboard/<int:request_id>/cancel/', views.cancel_request, name='cancel_request'),

    path('manage/', views.admin_dashboard, name='admin_dashboard'),
    path('manage/<int:request_id>/', views.admin_request_detail, name='admin_request_detail'),
]