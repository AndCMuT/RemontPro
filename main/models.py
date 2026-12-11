from tabnanny import verbose

from django.db import models
from django.contrib.auth.models import AbstractUser


class Service(models.Model):
    name = models.CharField(max_length=50)

    class Meta:
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"

    def __str__(self):
        return self.name


class User(AbstractUser):
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    full_name = models.CharField(max_length=100, verbose_name="Полное имя")


class Order(models.Model):

    PAYMENT_CHOICES = [
        ("card", "Банковская карта"),
        ("cash", "Наличные"),
    ]

    STATUS_CHOICES = [
        ("new", "Новая"),
        ("accepted", "Принята"),
        ("in_work", "В работе"),
        ("completed", "Выполнена"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="new")
    date = models.DateField()

    review = models.TextField(blank=True)

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"

    def __str__(self):
        return f"Заявка №{self.pk}"
