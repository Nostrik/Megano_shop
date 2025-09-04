from django.urls import path
from .views import (
    BasketListCreateAPIView,
    BasketDetailAPIview,
)


app_name = 'basket'

urlpatterns = [
    path('basket/', BasketListCreateAPIView.as_view(), name='basket-list'),
    path('basket/<int:pk>/', BasketDetailAPIview.as_view(), name='basket-detail'),
]
