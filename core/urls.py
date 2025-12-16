from django.urls import path
from .views import NavbarView, ProductListView
# from . import views  # will use in next step when we add API views
from .views import NavbarView, ProductListView, BannerListView
from .payment_views import CreateOrderView
from .auth_views import RegisterView, MeView
from .order_views import MyOrdersView

urlpatterns = [
    path('navbar/', NavbarView.as_view(), name='navbar'),
    path('products/', ProductListView.as_view(), name='product-list'),
    path('banners/', BannerListView.as_view(), name='banner-list'),
    path('register/', RegisterView.as_view(), name='register'),
    path('me/', MeView.as_view(), name='me'),
    path('create-order/', CreateOrderView.as_view(), name='create-order'),
    path('my-orders/', MyOrdersView.as_view(), name='my-orders'),
]
