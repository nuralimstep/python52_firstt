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


class User(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(
        max_length=50,
        verbose_name='name'
    )
    username = models.CharField(
        max_length=100,
        verbose_name='username'
    )
    email = models.EmailField(
        verbose_name='email'
    )
    phone = models.CharField(max_length=15)
    website = models.URLField(verbose_name='website')
    address = models.OneToOneField('Address', on_delete=models.CASCADE, verbose_name='address')
    company = models.ForeignKey('Company', on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.name}'


class Geo(models.Model):
    lat = models.DecimalField(max_digits=9, decimal_places=6, verbose_name='Latitude')
    lng = models.DecimalField(max_digits=9, decimal_places=6, verbose_name='Longitude')

    def __str__(self):
        return f'{self.lat}, {self.lng}'


class Address(models.Model):
    street = models.CharField(max_length=100, verbose_name='Street')
    suite = models.CharField(max_length=50, verbose_name='Suite')
    city = models.CharField(max_length=50, verbose_name='City')
    zipcode = models.CharField(max_length=20, verbose_name='Zipcode')
    geo = models.OneToOneField(Geo, on_delete=models.CASCADE, verbose_name='Geo')

    def __str__(self):
        return f'{self.street}, {self.city}'


class Company(models.Model):
    name = models.CharField(max_length=100, verbose_name='Company Name')
    catchPhrase = models.CharField(max_length=200, verbose_name='Catch Phrase')
    bs = models.CharField(max_length=200, verbose_name='Business')

    def __str__(self):
        return self.name
