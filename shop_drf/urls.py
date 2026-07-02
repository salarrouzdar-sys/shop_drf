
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
]
