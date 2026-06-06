from django.db import models

# Create your models here.
class Furniture(models.Model):
    CHOICES = (
        ('oq', 'OQ'),
        ('qora', 'QORA'),
        ('koʻk', 'KOʻK'),
        ('havorang', 'HAVORANG'),
        ('qizil', 'QIZIL'),
        ('yashil', 'YASHIL'),
        ('sariq', 'SARIQ'),
        ('binafsha', 'BINAFSHA'),
        ('olovrang', 'OLOVRANG'),
        ('pushti', 'PUSHTI'),
        ('kulrang', 'KULRANG'),
        ('jigarrang', 'JIGARRANG'),
    )
    TYPE_CHOICES = (
        ('oshxon uchun', 'OSHXONA UCHUN'),
        ('mehmonxona uchun', 'MEHMONXONA UCHUN'),
        ('yotoqxona uchun', 'YOTOQXONA UCHUN'),
    )
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=5)
    image = models.ImageField(upload_to='furniture/', default='furniture/default_furniture.jpg', blank=True, null=True)
    color = models.CharField(max_length=100, choices=CHOICES)
    type = models.CharField(max_length=100, choices=TYPE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

