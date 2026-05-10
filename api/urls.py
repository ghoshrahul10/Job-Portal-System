from django.urls import path
from .views import job_list, candidate_login_api

urlpatterns = [
    path('jobs/', job_list),
    path('login/', candidate_login_api),
]