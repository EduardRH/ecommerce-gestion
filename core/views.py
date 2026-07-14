from django.shortcuts import render
from django.conf import settings
from .models import Product

def product_catalog(request):
    # Auto-populate some sample products if database is empty
    if not Product.objects.exists():
        Product.objects.create(name="Smartphone X", description="Dispositivo de última generación con pantalla OLED de 6.7 pulgadas.", price=799.99)
        Product.objects.create(name="Laptop Pro 15", description="Portátil potente de 15 pulgadas, ideal para desarrollo y diseño gráfico.", price=1299.99)
        Product.objects.create(name="Auriculares Premium", description="Auriculares inalámbricos con cancelación activa de ruido inteligente.", price=199.99)

    products = Product.objects.all()
    context = {
        'products': products,
        'ENABLE_REPORTS': getattr(settings, 'ENABLE_REPORTS', False),
        'ENABLE_NOTIFICATIONS': getattr(settings, 'ENABLE_NOTIFICATIONS', False),
        'PRODUCT_NAME': getattr(settings, 'ACTIVE_PRODUCT', {}).get('NAME', 'E-commerce SPL')
    }
    return render(request, 'core/catalog.html', context)
