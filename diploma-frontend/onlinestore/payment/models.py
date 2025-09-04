from django.db import models


class Payment(models.Model):
    order_id = models.CharField(max_length=255)
    number = models.CharField(max_length=16)
    name = models.CharField(max_length=255)
    month = models.CharField(max_length=2)
    year = models.CharField(max_length=4)
    code = models.CharField(max_length=4)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for order {self.order_id}"
