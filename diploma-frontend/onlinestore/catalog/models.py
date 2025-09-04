from django.db import models


class Image(models.Model):
    src = models.CharField(max_length=255)
    alt = models.CharField(max_length=255)

    def __str__(self):
        return self.alt


class CatalogItem(models.Model):
    title = models.CharField(max_length=255)
    image = models.ForeignKey(Image, on_delete=models.CASCADE, related_name='catalog_items')
    subcategories = models.ManyToManyField('self', symmetrical=False, blank=True)

    def __str__(self):
        return self.title


class Category(models.Model):
    title = models.CharField(max_length=255, default="category name")
    image_src = models.CharField(max_length=255, default="default path")
    image_alt = models.CharField(max_length=255, default="default alt text")
    parent = models.ForeignKey('self', null=True, related_name='subcategories', on_delete=models.CASCADE)

    def __str__(self):
        return self.title


class Tag(models.Model):
    name = models.CharField(max_length=50)


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    count = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    freeDelivery = models.BooleanField(default=False)
    reviews = models.IntegerField(default=0)
    rating = models.FloatField(default=0.0)
    tags = models.ManyToManyField(Tag, blank=True)

    def __str__(self):
        return self.title


class ImageProduct(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='image_product')
    src = models.CharField(max_length=255)
    alt = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.alt or self.src


class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sales')
    price = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    sale_price = models.DecimalField(max_digits=10, decimal_places=2)
    date_from = models.DateField()
    date_to = models.DateField()
    title = models.CharField(max_length=255)

    def save(self, *args, **kwargs):
        self.price = self.product.price
        super().save(*args, **kwargs)


class Banner(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.FloatField()
    count = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    freeDelivery = models.BooleanField(default=False)
    reviews = models.IntegerField(default=0)
    rating = models.FloatField(default=0.0)
    tags = models.ManyToManyField(Tag, related_name='banners')


class BannerImage(models.Model):
    banner = models.ForeignKey(Banner, related_name='images', on_delete=models.CASCADE)
    src = models.CharField(max_length=255)
    alt = models.CharField(max_length=255)
