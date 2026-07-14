import sys
from importlib import reload
from django.test import TestCase, override_settings
from django.urls import reverse, clear_url_caches, NoReverseMatch
from core.models import Product

class SPLVariabilityTests(TestCase):

    def reload_urls(self):
        clear_url_caches()
        if 'ecommerce_project.urls' in sys.modules:
            reload(sys.modules['ecommerce_project.urls'])

    def setUp(self):
        # Create a sample product for testing
        Product.objects.create(name="Test Product", description="Test Description", price=10.00)

    @override_settings(ENABLE_REPORTS=True)
    def test_reports_enabled_behavior(self):
        self.reload_urls()
        
        # Verify URL is resolvable
        try:
            url = reverse('reports:export_pdf')
            self.assertEqual(url, '/reports/export-pdf/')
        except NoReverseMatch:
            self.fail("reports:export_pdf should be resolvable when ENABLE_REPORTS is True")
            
        # Verify HTML contains the export button
        response = self.client.get(reverse('core:catalog'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'id="btn-export-pdf"')
        self.assertContains(response, 'Exportar Catálogo a PDF')

    @override_settings(ENABLE_REPORTS=False)
    def test_reports_disabled_behavior(self):
        self.reload_urls()
        
        # Verify URL is NOT resolvable
        with self.assertRaises(NoReverseMatch):
            reverse('reports:export_pdf')
            
        # Verify HTML does NOT contain the export button
        response = self.client.get(reverse('core:catalog'))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'id="btn-export-pdf"')
        self.assertNotContains(response, 'Exportar Catálogo a PDF')

    @override_settings(ENABLE_NOTIFICATIONS=True)
    def test_notifications_enabled_behavior(self):
        self.reload_urls()
        
        # Verify URL is resolvable
        try:
            url = reverse('notifications:api')
            self.assertEqual(url, '/notifications/api/')
        except NoReverseMatch:
            self.fail("notifications:api should be resolvable when ENABLE_NOTIFICATIONS is True")
            
        # Verify API returns 200 and JSON with notifications
        response = self.client.get(reverse('notifications:api'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/json')
        self.assertContains(response, 'Oferta Especial')
        self.assertContains(response, 'Smartphone X')

    @override_settings(ENABLE_NOTIFICATIONS=False)
    def test_notifications_disabled_behavior(self):
        self.reload_urls()
        
        # Verify URL is NOT resolvable
        with self.assertRaises(NoReverseMatch):
            reverse('notifications:api')
            
        # Verify HTML does NOT contain notifications element
        response = self.client.get(reverse('core:catalog'))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'id="notificationWrapper"')

