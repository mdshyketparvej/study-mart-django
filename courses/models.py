from django.db import models

# Create your models here.
class QuickSignup(models.Model):
    PREFERENCE_CHOICES =[
        ("email","Email"),
        ("phone","Phone")
    ]
    name = models.CharField(max_length=25)
    phone = models.CharField(max_length=11, blank=True)
    email = models.EmailField(blank=True, null=True)
    preference = models.CharField(max_length=10, choices=PREFERENCE_CHOICES, default="emailpython ")
    remember_me = models.BooleanField(default=False)


    def __str__(self):
        return self.name
