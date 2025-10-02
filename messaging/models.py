from django.db import models

from django.contrib.auth.models import User


class Conversation(models.Model):
    title = models.CharField(max_length=100)

    participants = models.ManyToManyField(User)

    is_read = models.BooleanField()
    

class Message(models.Model):
    body = models.TextField(default="")

    author = models.ForeignKey(User, on_delete=models.CASCADE)
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name="messages")
