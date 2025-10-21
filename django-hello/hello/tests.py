# File: /django-hello/hello/tests.py

from django.test import TestCase
from django.urls import reverse

class HelloViewTests(TestCase):
    def test_index_view(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Bonjour, le monde de Django !")