from django.http import JsonResponse, Http404
from django.conf import settings

def api_notifications(request):
    # Guard clause: Check if notifications are enabled
    if not getattr(settings, 'ENABLE_NOTIFICATIONS', False):
        raise Http404("El módulo de notificaciones está deshabilitado en esta variante.")
    
    notifications = [
        {
            'id': 1,
            'title': '¡Oferta Especial!',
            'message': 'Obtén un 10% de descuento en el Smartphone X usando el código TECH10.',
            'time': 'Hace 5 mins'
        },
        {
            'id': 2,
            'title': 'Envío Gratis',
            'message': 'Envío nacional gratuito en compras superiores a $500.',
            'time': 'Hace 1 hora'
        },
        {
            'id': 3,
            'title': 'Stock Limitado',
            'message': 'Solo quedan 3 unidades de Laptop Pro 15 en almacén.',
            'time': 'Hace 2 horas'
        }
    ]
    return JsonResponse({'notifications': notifications})
