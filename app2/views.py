from django.http import JsonResponse
from shared_models.models import Product

def product_list(request):
    products = Product.objects.all().values('name', 'price', 'created_at', 'updated_at')
    return JsonResponse(list(products), safe=False)
