import datetime

from django.core.exceptions import ValidationError
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
# Create your models here.

class Delivery(models.Model):
    date=models.DateField(help_text="Дата бронирования")
    time=models.TimeField(help_text="Время бронирования")
    number_of_guests=models.PositiveIntegerField(default=1, help_text="Количество гостей")
    name=models.CharField(max_length=100, help_text="ФИО")
    number=PhoneNumberField(region='RU',help_text="Номер телефона")
    created_at=models.DateTimeField(auto_now_add=True)

    def clean(self):
        opening_time = datetime.time(8, 0)
        closing_time = datetime.time(22, 0)
        if self.time < opening_time:
            raise ValidationError({'time': 'Кафе открывается в 8:00.'})
        if self.time > closing_time:
            raise ValidationError({'time': 'Кафе работает до 22:00.'})

        if self.date < datetime.date.today():
            raise ValidationError({'date': ' Нельзя забронировать на прошедшую дату.'})
    def __str__(self):
        return f"{self.name} - {self.date} {self.time} ({self.number_of_guests} гост.)"


    class Meta:0
        ordering=['-date', '-time']
        verbose_name = 'Бронирование'
        verbose_name_plural = 'Бронирования'


