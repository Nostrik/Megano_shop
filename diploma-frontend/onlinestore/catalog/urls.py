from django.urls import path
from .views import (
    CategoryListView,
    CatalogView,
    test_view,
    CatalogPopularView,
    CatalogLimitedView,
    SaleListView,
    BannerListView,
)

app_name = 'catalog'

urlpatterns = [
    path('categories', CategoryListView.as_view(), name='categories'),
    path('catalog', CatalogView.as_view(), name='catalog'),
    path('products/popular', CatalogPopularView.as_view(), name='popular'),
    path('products/limited', CatalogLimitedView.as_view(), name='limited'),
    path('sales', SaleListView.as_view(), name='sales'),
    path('banners', BannerListView.as_view(), name='banners'),
]
