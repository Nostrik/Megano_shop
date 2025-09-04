from django.urls import path
from .views import OrdersView, OrderDetailView

app_name = 'order'

urlpatterns = [
    path('orders', OrdersView.as_view(), name='orders'),
    path('orders/<int:id>', OrderDetailView.as_view(), name='order-detail')
]
