from django.urls import path
from .views import ProductDetailView, ProductReviewView

urlpatterns = [
    path("product/<int:id>", ProductDetailView.as_view(), name="get_product__id_"),
    path("product/<int:id>/review", ProductReviewView.as_view(), name="post_product__id__review"),
]
