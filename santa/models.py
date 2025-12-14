from django.db import models

# Create your models here.
class Participant(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

class Exclusion(models.Model):
    giver = models.ForeignKey(Participant, on_delete=models.CASCADE, related_name="giver")
    receiver = models.ForeignKey(Participant, on_delete=models.CASCADE, related_name="receiver")

class Assignment(models.Model):
    giver = models.ForeignKey(Participant, on_delete=models.CASCADE, related_name="gift_giver")
    receiver = models.ForeignKey(Participant, on_delete=models.CASCADE, related_name="gift_receiver")
