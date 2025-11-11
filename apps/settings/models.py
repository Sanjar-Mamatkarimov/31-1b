from django.db import models

class Settings(models.Model):
    name_site = models.CharField("Название сайта", max_length=255)
    description_site = models.TextField("Описание сайта")
    logo_site = models.ImageField("Логотип сайта", upload_to='logos/')
    number_site = models.CharField("Номер телефона", max_length=20)
    email_site = models.EmailField("Email")
    locate = models.CharField("Адрес", max_length=255)
    work_time = models.CharField("Время работы", max_length=100)
    
    class Meta:
        verbose_name = "Настройка сайта"
        verbose_name_plural = "Настройки сайта"

    def __str__(self):
        return self.name_site

