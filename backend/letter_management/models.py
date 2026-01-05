from django.db import models

# Create your models here.
from django.db import models
from user_management.models import Clients

from enum.letter import LetterStatus, LetterReviewStatus

class Letter(models.Model):
    id = models.AutoField(primary_key=True,auto_created=True)
    client = models.ForeignKey(Clients, on_delete=models.CASCADE)
    letter_id = models.TextField(max_length=50)
    title = models.CharField(max_length=1000)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.TextField(max_length=100)
    updated_at = models.DateTimeField(auto_now=True)
    review_status = models.CharField(max_length=50, choices=LetterReviewStatus.CHOICES)
    review_comments = models.TextField(blank=True, null=True)
    reviewer_email = models.TextField(max_length=100, blank=True, null=True)
    letter_url = models.TextField(max_length=1000, blank=True, null=True)
    is_first = models.BooleanField(default=False)
    status = models.CharField(max_length=50, choices=LetterStatus.CHOICES)

    def __str__(self):
        return self.title
    

class letterSettings(models.Model):
    client = models.ForeignKey(Clients, on_delete=models.CASCADE)
    client_brief = models.TextField(max_length=5000, blank=True, null=True)
    client_instructions = models.TextField(max_length=50000, blank=True, null=True)
    client_memory = models.JSONField(blank=True, null=True, default=dict)
