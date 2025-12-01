from django.urls import path
from bboard.views import index, by_rubric, BbCreateView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('add/', BbCreateView.as_view(), name='add'),
    path('<int:rubric_id>/', by_rubric, name='by_rubric'),
    path('', index, name='index'),
]