from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from product.views import BrandView, CategoryView, ProductView

route = DefaultRouter()
route.register("brand", BrandView)
route.register("category", CategoryView)
route.register("product", ProductView)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(route.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/doc/', SpectacularRedocView.as_view(url_name='schema')),
]
