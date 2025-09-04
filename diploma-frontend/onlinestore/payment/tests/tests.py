from rest_framework.test import APITestCase
from django.urls import reverse


class PaymentAPITest(APITestCase):
    def test_successful_payment(self):
        url = reverse('payment:post_payment', args=['12345'])
        data = {
            "number": "9999999999999999",
            "name": "AnnoyingOrange",
            "month": "02",
            "year": "2025",
            "code": "123",
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['message'], "Payment processed successfully")

    def test_invalid_payment_data(self):
        url = reverse('payment:post_payment', args=['12345'])
        data = {
            "number": "",  # invalid
            "name": "Annoying Orange",
            "month": "02",
            "year": "2025",
            "code": "123"
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 400)
