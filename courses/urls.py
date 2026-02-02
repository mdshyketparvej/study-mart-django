from django.urls import path
from . import views
urlpatterns = [
    path('',views.course),
    path('ds/', views.data_science),
    path('bd/', views.big_data),
    path('da/', views.data_analysis),
    path('dl/', views.deep_learning,name='dl'),
    ]