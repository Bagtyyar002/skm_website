from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('lang/', views.set_language, name='set_language'),
    path('page/<slug:slug>/', views.page_detail, name='page_detail'),
]
