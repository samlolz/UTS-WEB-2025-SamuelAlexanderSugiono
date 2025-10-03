from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'), # name='logout'
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('vacancies/', views.vacancies_view, name='vacancies'), # name='vacancies'
    path('vacancies/apply/', views.apply_confirmation_view, name='apply_confirmation'),
    path('confirm_internship/', views.confirm_internship_view, name='confirm_internship'),
    path('confirm_internship/', views.confirm_internship_view, name='confirm_internship'), # name='confirm_internship'
    path('certificate/', views.certificate_view, name='certificate'), # name='certificate'
    path('certificate/download/', views.download_certificate_view, name='download_certificate'),
    path('report/', views.report_view, name='report'), # name='report'
    path('', views.login_view, name='root'),
]