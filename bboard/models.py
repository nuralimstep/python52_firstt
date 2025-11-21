from django.db import models

# Create your models here.

class Bb(models.Model):  # название базы данных или "модель"
    title = models.CharField(
        max_length=50,
        verbose_name='Product',
    )
    content = models.TextField(
        null=True,
        blank=True,
        verbose_name='About'
    )
    price = models.FloatField(
        null=True,
        blank=True,
        verbose_name='Price'
    )
    published = models.DateTimeField(
        auto_now_add=True,
        db_index = True,
        verbose_name='Published'
    )


    def __str__(self):
        return f'Advert: {self.title}'

    class Meta:
        verbose_name = 'advert'
        ordering = ['-published']