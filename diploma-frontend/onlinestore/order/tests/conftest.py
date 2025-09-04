import pytest
from django_extensions.management.commands.export_emails import full_name
from order.models import Order


@pytest.fixture
def sample_order(db):
    return Order.objects.create(
        full_name="John Doe",
        email="john@example.com",
        phone="123456789",
        delivery_type="courier",
        payment_type="card",
        total_cost=100.0,
        status="accepted",
        city="City",
        address="Street 1",
    )
