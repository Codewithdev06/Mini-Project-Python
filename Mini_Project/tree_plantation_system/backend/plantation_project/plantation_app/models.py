from django.db import models

class UserProfile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20)  # admin / user

    def __str__(self):
        return self.name


class Plantation(models.Model):
    species = models.CharField(max_length=100)
    count = models.IntegerField()
    location = models.CharField(max_length=100)
    plantation_date = models.DateField()
    planted_by = models.CharField(max_length=100)

    def __str__(self):
        return self.species


class Monitoring(models.Model):
    plantation = models.ForeignKey(Plantation, on_delete=models.CASCADE)
    status = models.CharField(max_length=20)
    height_cm = models.IntegerField()
    inspection_date = models.DateField()
    remarks = models.TextField()
