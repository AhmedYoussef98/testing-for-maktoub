from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Plans(models.Model):
    plan_id = models.AutoField(primary_key=True,auto_created=True)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    number_of_users = models.IntegerField()
    number_of_letters = models.IntegerField()
    number_of_saved_letters = models.IntegerField()

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Plans'


class Clients(models.Model):
    client_id = models.AutoField(primary_key=True, auto_created=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    plan = models.ForeignKey(Plans, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Client'


class Users(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    client = models.ForeignKey(Clients, on_delete=models.CASCADE) 
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=50, choices=[('admin', 'Admin'), ('user', 'User')], default='user')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.user.username} ({self.role}) client: {self.client.name}'
    
    class Meta:
        verbose_name = 'Users'

class ClientUsage(models.Model):
    client = models.ForeignKey(Clients, on_delete=models.CASCADE) 
    letters_sent = models.IntegerField(default=0)
    saved_letters = models.IntegerField(default=0)
    letters_generated = models.IntegerField(default=0)
    month_year = models.CharField(max_length=7)  

    def __str__(self):
        return f'Usage for {self.client.name} in {self.month_year}'
    
    class Meta:
        verbose_name = 'ClientUsage'