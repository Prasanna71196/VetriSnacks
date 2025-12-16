from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from .models import SiteSettings, NavbarItem, Product
from .serializers import (
    SiteSettingsSerializer,
    NavbarItemSerializer,
    ProductSerializer,
)

class NavbarView(APIView):
    def get(self, request):
        settings_instance = SiteSettings.objects.first()
        settings_data = SiteSettingsSerializer(settings_instance).data if settings_instance else None

        navbar_items = NavbarItem.objects.order_by('position', 'order')
        navbar_data = NavbarItemSerializer(navbar_items, many=True).data

        return Response({
            'site': settings_data,
            'navbar': navbar_data,
        })

class ProductListView(APIView):
    def get(self, request):
        products = Product.objects.order_by('-created_at')
        data = ProductSerializer(products, many=True).data
        return Response(data)

from .models import SiteSettings, NavbarItem, Product, Banner
from .serializers import (
    SiteSettingsSerializer,
    NavbarItemSerializer,
    ProductSerializer,
    BannerSerializer,
)

class BannerListView(APIView):
    def get(self, request):
        banners = Banner.objects.order_by('order')
        data = BannerSerializer(banners, many=True).data
        return Response(data)
