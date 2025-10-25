from django.urls import path
from .views import filtering

urlpatterns = [
    path('/api/products/analytics/', filtering)
]