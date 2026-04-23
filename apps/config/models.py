from django.db import models

# Create your models here.
class CompanyInfo(models.Model):
    name = models.CharField("Название компании", max_length=100)
    description = models.TextField("Описание")
    logo = models.ImageField("Логотип", upload_to='logo/')
    phone = models.CharField("Телефон", max_length=20)
    email = models.EmailField("Email")
    address = models.CharField("Адрес", max_length=255)
    social_links = models.TextField("Соцсети")

    def __str__(self):
        return self.name

class Service(models.Model):
    title = models.CharField("Название услуги", max_length=100)
    description = models.TextField("Описание")
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    image = models.ImageField("Изображение", upload_to='services/')

    def __str__(self):
        return self.title