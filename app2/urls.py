from django.urls import path, include
from .views import product_list

urlpatterns = [
    path('products/', product_list, name='product_list'),
    path('core/', include('django_core.urls')),
]
