# Create web/urls.py and paste the following
from django.urls import path
from . import views
from django.views.generic import TemplateView

app_name = "web"

urlpatterns = [
    path('', views.airport_route_view, name='airport_route'),
    path('add-airport/', views.add_airport, name='add_airport'),

]