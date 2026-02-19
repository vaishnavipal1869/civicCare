from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('report/', views.report_issue, name='report_issue'),
    path('list/', views.issue_list, name='issue_list'),
    path('<int:pk>/', views.issue_detail, name='issue_detail'),
    path('<int:pk>/edit/', views.edit_issue, name='edit_issue'),
    path('my-issues/', views.my_issues, name='my_issues'),
]
