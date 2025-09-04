from django.core.management.base import BaseCommand
from django.utils import timezone
from catalog.models import Product, Category, Tag, ImageProduct
from faker import Faker
import random


class Command(BaseCommand):
    help = "Заполняет базу тестовыми товарами"

    def handle(self, *args, **kwargs):
        fake = Faker()

        categories = Category.objects.all()
        if not categories.exists():
            for _ in range(5):
                Category.objects.create(name=fake.word().capitalize())

        categories = Category.objects.all()

        if not Tag.objects.exists():
            for _ in range(10):
                Tag.objects.create(name=fake.word())
        tags = list(Tag.objects.all())

        for _ in range(50):

            product = Product.objects.create(
                category=random.choice(categories),
                price=round(random.uniform(100, 5000), 2),
                count=random.randint(1, 50),
                date=timezone.make_aware(fake.date_time_this_year()),
                title=fake.catch_phrase(),
                description=fake.paragraph(nb_sentences=3),
                freeDelivery=random.choice([True, False]),
                rating=round(random.uniform(1.0, 5.0), 1),
            )
            product.tags.set(random.sample(tags, random.randint(0, len(tags))))

            for _ in range(random.randint(1, 3)):
                ImageProduct.objects.create(
                    product=product,
                    src=fake.image_url(),
                    alt=fake.sentence(nb_words=3),
                )

        self.stdout.write(self.style.SUCCESS("Тестовые товары добавлены"))
