import pytest
from catalog.models import Category, Product


@pytest.fixture
def parent_category(db):
    return Category.objects.create(
        title="Video Cards",
        image_src="/3.png",
        image_alt="Video Cards image",
    )


@pytest.fixture
def subcategory(db, parent_category):
    return  Category.objects.create(
        title="NVIDIA",
        image_src="/4.png",
        image_alt="NVIDIA image",
        parent=parent_category
    )


@pytest.fixture
def create_products():
    def make_products(count=15):
        category = Category.objects.create(title="Test Category")
        return [
            Product.objects.create(
                title=f"Product {i}",
                price=111,
                count=i,
                reviews=15 - i,
                category=category,
            )
            for i in range(count)
        ]
    return make_products
